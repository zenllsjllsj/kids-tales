"""Tiny ComfyUI client used by stills.py (copied from the kids-story engine so this repo stands alone).

Server and folders come from kids-tales/config.json (engine/paths.py). Start ComfyUI with kt.restart_comfy() or
tools/comfy_start.ps1 (UTF-8 forced, or an emoji in a node's log kills it on a non-UTF-8 console).
"""
import json
import os
import shutil
import time
import urllib.request
import uuid

import paths

SERVER = paths.COMFY_SERVER
COMFY = paths.COMFY
OUTPUT = os.path.join(COMFY, "output")
INPUT = os.path.join(COMFY, "input")
PREFIX = "kids_story"   # every file this project makes lands under output/kids_story/


def post(path, data):
    req = urllib.request.Request(SERVER + path, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=300).read())


def get(path):
    return json.loads(urllib.request.urlopen(SERVER + path, timeout=120).read())


def alive():
    try:
        get("/system_stats")
        return True
    except Exception:
        return False


def run(graph, poll=3.0, label=""):
    """Queue a graph, wait for it, return its outputs dict. Raises on a ComfyUI error."""
    pid = post("/prompt", {"prompt": graph, "client_id": str(uuid.uuid4())})["prompt_id"]
    t0 = time.time()
    while True:
        time.sleep(poll)
        try:
            h = get(f"/history/{pid}")
        except (TimeoutError, OSError) as e:   # server blocks during model loads / VAE decode (shared GPU): keep waiting
            print(f"  {label}: poll failed ({e.__class__.__name__}), retrying", flush=True)
            time.sleep(15)
            continue
        if pid not in h:
            continue
        st = h[pid].get("status", {})
        if st.get("status_str") == "error":
            raise RuntimeError(f"{label}: ComfyUI error {json.dumps(st.get('messages'))[:1500]}")
        if h[pid].get("outputs"):
            print(f"  {label}: {time.time() - t0:.0f}s", flush=True)
            return h[pid]["outputs"]


def out_path(item):
    """absolute path of an output item {'filename','subfolder','type'}"""
    return os.path.join(OUTPUT, item.get("subfolder", ""), item["filename"])


def upload(local_path, sub):
    """copy a local image into ComfyUI/input/<PREFIX>/<sub>/ and return the LoadImage name"""
    d = os.path.join(INPUT, PREFIX, sub)
    os.makedirs(d, exist_ok=True)
    name = os.path.basename(local_path)
    shutil.copy(local_path, os.path.join(d, name))
    return f"{PREFIX}/{sub}/{name}"
