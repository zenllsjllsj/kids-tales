"""Write a new kids-tales story.py with an AI, then voices + check + storyboard (a dashboard "story" job).

  python ai_story.py <slug> --request state/story_<id>.json
request: {"title", "notes", "outline" (OUTLINES.md section text or ""), "backend", "model", "revise" (feedback on the
current story.py, or "")}

Backends (config.json "ai_backend", per job from the dashboard):
  claude    Claude Code CLI, print mode with NO tools (it only answers with the file; this script writes it)
  opencode  `opencode run` with a model from opencode's own config (e.g. ollama/qwen3:14b or a router model)
  ollama    the local Ollama API (GPU: the dashboard queues these jobs in the GPU lane)
  openai    any OpenAI-compatible /v1/chat/completions server (LM Studio, a router), key from an env variable
Loop: ask -> write stories/<slug>/story.py -> voices.py -> check.py; on errors send them back, up to --rounds times.
The AI never runs commands or writes files itself.
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

DASH = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(DASH)
ENGINE = os.path.join(HOME, "engine")
STORIES = os.path.join(HOME, "stories")
sys.path.insert(0, ENGINE)
import paths  # noqa: E402

NO_WINDOW = 0x08000000
EXAMPLE = "ant-grasshopper"   # finished, reviewed, written with storykit
try:
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
except Exception:
    pass


def log(msg):
    print(f"{time.strftime('%H:%M:%S')} {msg}", flush=True)


# ---------------------------------------------------------------- prompt

def voices_in_use():
    seen = {}
    for f in glob.glob(os.path.join(STORIES, "*", "story.py")):
        for m in re.finditer(r'"(\w\w-\w\w-\w+Neural)"', open(f, encoding="utf-8").read()):
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
    return sorted(seen, key=lambda v: -seen[v])


def rules():
    txt = open(os.path.join(HOME, "OUTLINES.md"), encoding="utf-8").read() if os.path.exists(
        os.path.join(HOME, "OUTLINES.md")) else ""
    m = re.search(r"กติกาเดิมทุกเรื่อง:(.*?)\n\n", txt, re.S)
    return m.group(1).strip() if m else ""


def build_prompt(slug, req):
    example = open(os.path.join(STORIES, EXAMPLE, "story.py"), encoding="utf-8").read()
    kit = open(os.path.join(ENGINE, "storykit.py"), encoding="utf-8").read()
    want = req.get("outline") or ""
    if req.get("notes"):
        want += "\n\nNotes from the producer:\n" + req["notes"]
    return f"""You write story.py files for "kids-tales", an engine that turns one file into a ~6:48 English 3D-cartoon
kids' film: 50 parts of exactly 8 seconds, each part = one AI video clip (MiniMax-H3 via tela) made from a shot
text, character reference boards and a forced voice track (edge-tts).

Write a NEW story.py for the story below, in exactly the same structure, style and level of detail as the example
(a finished, approved episode). Keep every name the engine reads: SHORT, TITLE, SUBTITLE, MORAL, OUT_NAME, NOTE, RISK,
VOICES, COLOR, LINES, BOARDS, BOARD_SEEDS, DESC, SHORTD, LOC, PARTS, BEDS, SPOT, SFX, MUSIC and anything else the
example defines at module level. Use storykit exactly like the example does.

THE STORY
Title: {req.get('title')}
Folder (slug): {slug}
{want.strip()}

HARD RULES (the engine's check.py enforces most of them)
- 50 parts, numbered 1..50, in 5 acts of ~10 parts, with the "# act N: name" comments in LINES and the
  "# ---------------- act N: name ----------------" comments in PARTS like the example.
- Every LINES entry is used by exactly one part; each part has at most one line, normally exactly one.
- A spoken line must END before 7.85 s of its part: keep lines short, about 8-16 words (~2.5 words/s, slow voices).
  The narrator's line also has to fit in 8 s from where it starts.
- Shot text: one clear camera shot per part, concrete and visual, the characters named with their SHORTD, same
  places from LOC; no signs, letters or writing anywhere in a shot; crowds stay off-screen; no one is hurt or eaten.
- Main characters: at most 6-7, each looks very different (colour, clothes, size). BOARDS = full description for
  the reference image, DESC = shorter, SHORTD = a few words. Character keys are lowercase; VOICES keys uppercase + "N".
- VOICES: only these edge-tts voices (narrator "N" first, like the example): {', '.join(voices_in_use())}.
  Give every character a voice that suits it; reuse the example's rubberband post-filters style.
- SHORT must be a new 2-3 letter code; OUT_NAME = snake_case of the title.
- Gentle for ages 3-8, warm ending, the moral in MORAL starts with "Remember:".
- Project rules: {rules()}

OUTPUT
Reply with the complete story.py only, in ONE ```python code block. No explanations before or after it.

=== engine/storykit.py (imported by story.py) ===
```python
{kit}
```

=== EXAMPLE: stories/{EXAMPLE}/story.py ===
```python
{example}
```
"""


def fix_prompt(base, code, problems):
    return (base + f"\n\nYour previous story.py:\n```python\n{code}\n```\n\nThe engine's checks failed:\n{problems}\n\n"
            "Fix every problem (shorten lines that run too long, make LINES and PARTS match, etc.) and reply with "
            "the COMPLETE corrected story.py in ONE ```python code block, nothing else.")


def revise_prompt(base, code, feedback):
    return (base + f"\n\nThis is the current story.py:\n```python\n{code}\n```\n\nThe producer wants these changes:\n"
            f"{feedback}\n\nReply with the COMPLETE revised story.py in ONE ```python code block, nothing else.")


# ---------------------------------------------------------------- backends

def find_claude():
    exe = paths.C.get("claude_exe") or shutil.which("claude")
    if exe and os.path.exists(exe):
        return exe
    # the Claude desktop app's bundled Claude Code (the folder name changes with every update)
    hits = glob.glob(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Claude-Data", "*", "claude-code", "*", "*",
                                  "claude.exe"))
    return max(hits, key=os.path.getmtime) if hits else None


def ask_claude(prompt, model):
    exe = find_claude()
    if not exe:
        raise RuntimeError("Claude Code not found: set claude_exe in config.json")
    cmd = [exe, "-p", "--tools", "", "--no-session-persistence", "--strict-mcp-config", "--output-format", "text"]
    model = model or paths.C.get("claude_model") or ""
    if model:
        cmd += ["--model", model]
    work = tempfile.mkdtemp(prefix="kt_ai_")   # empty folder: no project CLAUDE.md, nothing to read
    env = dict(os.environ)
    if env.get("CLAUDECODE"):   # started from inside a Claude Code session: drop that session's host wiring
        for k in list(env):
            if k.startswith(("CLAUDE_CODE_", "CLAUDE_AGENT_SDK", "CLAUDE_PLUGIN_")) or k in (
                    "CLAUDECODE", "ANTHROPIC_BASE_URL", "USE_LOCAL_OAUTH", "USE_STAGING_OAUTH"):
                env.pop(k)
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           cwd=work, timeout=3600, creationflags=NO_WINDOW, env=env)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if r.returncode:
        msg = (r.stderr or r.stdout)[-800:]
        if "Not logged in" in msg or "/login" in msg:
            msg += ("\n-> this Claude Code has no login of its own. Run it once in a terminal and sign in: "
                    f'"{exe}"  then type /login (or set ANTHROPIC_API_KEY). The desktop app keeps its login to itself.')
        raise RuntimeError(f"claude exited {r.returncode}: {msg}")
    return r.stdout


def ask_opencode(prompt, model):
    exe = paths.C.get("opencode_exe") or shutil.which("opencode")
    if not exe:
        raise RuntimeError("OpenCode not found: set opencode_exe in config.json")
    work = tempfile.mkdtemp(prefix="kt_ai_")
    pf = os.path.join(work, "request.md")
    open(pf, "w", encoding="utf-8").write(prompt)
    cmd = [exe, "run", "--format", "json", "-f", pf]
    if model:
        cmd += ["-m", model]
    cmd += ["--", "Follow the instructions in the attached request.md exactly. Do not create or edit any files; "
                  "reply with the story.py in one python code block."]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=work,
                           timeout=7200, creationflags=NO_WINDOW, shell=exe.lower().endswith((".cmd", ".bat")))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    texts = []
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        part = ev.get("part") or {}
        if (ev.get("type") == "text" or part.get("type") == "text") and part.get("text"):
            texts.append(part["text"])
    if not texts and r.returncode:
        raise RuntimeError(f"opencode exited {r.returncode}: {(r.stderr or r.stdout)[-800:]}")
    return "\n".join(texts) or r.stdout


def _post(url, body, headers=None, timeout=7200):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json",
                                                                   **(headers or {})})
    return urllib.request.urlopen(req, timeout=timeout)


def ask_ollama(prompt, model):
    base = paths.C.get("ollama_url") or "http://127.0.0.1:11434"
    model = model or paths.C.get("ollama_model") or "qwen3:14b"
    body = {"model": model, "stream": True, "messages": [{"role": "user", "content": prompt}],
            "options": {"num_ctx": int(paths.C.get("ollama_ctx") or 32768), "temperature": 0.7}}
    out, n, t0 = [], 0, time.time()
    with _post(base + "/api/chat", body) as resp:
        for line in resp:
            ev = json.loads(line)
            out.append((ev.get("message") or {}).get("content", ""))
            n += 1
            if n % 500 == 0:
                log(f"  ollama {model}: {n} tokens, {time.time() - t0:.0f} s")
            if ev.get("done"):
                break
    try:   # give the VRAM back to tela straight away
        _post(base + "/api/generate", {"model": model, "keep_alive": 0}, timeout=60).read()
    except Exception:
        pass
    return "".join(out)


def ask_openai(prompt, model):
    base = (paths.C.get("openai_url") or "http://127.0.0.1:1234").rstrip("/")
    key = os.environ.get(paths.C.get("openai_key_env") or "OPENAI_API_KEY", "")
    body = {"model": model or paths.C.get("openai_model") or "", "temperature": 0.7,
            "messages": [{"role": "user", "content": prompt}]}
    with _post(base + "/v1/chat/completions", body, {"Authorization": f"Bearer {key}"} if key else {}) as resp:
        return json.load(resp)["choices"][0]["message"]["content"]


BACKENDS = {"claude": ask_claude, "opencode": ask_opencode, "ollama": ask_ollama, "openai": ask_openai}


def extract_code(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    code = max(blocks, key=len) if blocks else text
    if "LINES" not in code or "PARTS" not in code:
        raise RuntimeError("the answer has no story.py in it (no LINES / PARTS)")
    return code.strip() + "\n"


# ---------------------------------------------------------------- checks

def run_py(args, timeout=1800):
    r = subprocess.run([sys.executable, "-u", *args], cwd=ENGINE, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout, env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                       creationflags=NO_WINDOW)
    return r.returncode, (r.stdout + r.stderr)


def check_story(slug):
    """'' when the story passes, else the problems to send back"""
    code, out = run_py(["-c", f"import kt; S = kt.load({slug!r}); print(len(S.PARTS), 'parts', len(S.LINES), 'lines')"])
    if code:
        return "story.py does not load:\n" + out[-2500:]
    log("  " + out.strip().splitlines()[-1])
    code, out = run_py(["voices.py", slug])
    if code:
        return "voices.py failed (a VOICES entry is probably wrong):\n" + out[-2500:]
    log("  voices OK")
    code, out = run_py(["check.py", slug])
    tail = out.strip().splitlines()[-1] if out.strip() else ""
    if code or tail != "OK":
        probs = [l for l in out.splitlines() if not re.match(r"^\s*\d+\s", l)]
        return "check.py:\n" + "\n".join(probs)[-3000:]
    log("  check.py OK")
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--request", required=True)
    ap.add_argument("--rounds", type=int, default=3)
    a = ap.parse_args()
    req = json.load(open(a.request, encoding="utf-8"))
    slug = a.slug
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", slug):
        sys.exit("bad slug")
    root = os.path.join(STORIES, slug)
    os.makedirs(root, exist_ok=True)
    story = os.path.join(root, "story.py")
    backend = req.get("backend") or paths.C.get("ai_backend") or "claude"
    ask = BACKENDS[backend]
    model = req.get("model") or ""
    base = build_prompt(slug, req)
    if req.get("revise"):
        if not os.path.exists(story):
            sys.exit("nothing to revise: no story.py yet")
        prompt = revise_prompt(base, open(story, encoding="utf-8").read(), req["revise"])
    else:
        if os.path.exists(story):
            sys.exit(f"{story} already exists (use revise)")
        prompt = base
    meta_path = os.path.join(root, "ai.json")
    meta = json.load(open(meta_path, encoding="utf-8")) if os.path.exists(meta_path) else {}
    meta.update(backend=backend, model=model, title=req.get("title"), approved=False,
                history=meta.get("history", []) + [{"at": time.strftime("%Y-%m-%d %H:%M:%S"),
                                                    "revise": req.get("revise") or ""}])
    log(f"{slug}: writing story.py with {backend}{' ' + model if model else ''} (prompt {len(prompt) // 1000} kB)")
    problems = "?"
    for rnd in range(1, a.rounds + 1):
        t0 = time.time()
        answer = ask(prompt, model)
        log(f"round {rnd}: answer {len(answer) // 1000} kB in {time.time() - t0:.0f} s")
        try:
            code = extract_code(answer)
        except RuntimeError as e:
            problems = str(e)
            log("  " + problems)
            prompt = base + "\n\nYour last answer had no usable code block. " + "Reply with ONE ```python block."
            continue
        if os.path.exists(story):
            shutil.copy(story, os.path.join(root, f"story.py.r{rnd - 1}"))
        open(story, "w", encoding="utf-8").write(code)
        problems = check_story(slug)
        if not problems:
            break
        log("  problems:\n" + problems[:1500])
        prompt = fix_prompt(base, code, problems)
    meta["rounds"], meta["ok"] = rnd, not problems
    json.dump(meta, open(meta_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if problems:
        log("still failing after the last round: fix it from chat, or ask for a revision with notes")
        sys.exit(1)
    for f in glob.glob(os.path.join(root, "story.py.r*")):
        os.remove(f)
    code, out = run_py(["storyboard_md.py", slug])
    log("storyboard.md written" if not code else "storyboard_md.py failed:\n" + out[-800:])
    log(f"DONE: {slug} is ready for review (script tab), then boards and music")


if __name__ == "__main__":
    main()
