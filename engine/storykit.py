"""Shared helpers for story.py files written from 2026-12-11 on (older stories keep their own copies).

    from storykit import Kit, EMPTY, NOBODY, beds, narr_at
    K = Kit(LINES, SHORTD)
    part, say, keep, alone = K.part, K.say, K.keep, K.alone

tela lessons built in (see the docstrings of jack-beanstalk and golden-goose): empty shots get a "no characters"
retention; groups get exact counts and left-to-right places; two-shots are side views with fixed sides; a character
who is "met" is in the shot from frame 1; tiny props sit on an open palm towards the camera; never signs or shop
names; in animal worlds never say "villagers" (say "animal friends").
"""

SHOT = "[Shot 1 | 0.0-8.0s] "
NUM = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}
EMPTY = ("There are no characters in this shot, only the place itself. Keep the place, light and colours the same "
         "for the whole clip.")
NOBODY = " From the very first frame to the last, nobody else comes into the shot."


class Kit:
    def __init__(self, lines, shortd):
        self.lines, self.shortd = lines, shortd

    def q(self, n, k=0):
        """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
        return '"' + [t for p, w, t in self.lines if p == n and w != "N"][k] + '"'

    def keep(self, *who, extra=""):
        """exact-count retention for a shot with several characters"""
        names = [self.shortd[c] for c in who]
        listed = ", ".join(names[:-1]) + " and " + names[-1]
        return (f"Keep everyone the same for the whole clip: exactly {NUM[len(who)]} main characters, each appearing "
                f"once: {listed}. Never a copy of anyone.{extra}")

    def alone(self, c, extra=""):
        d = self.shortd[c]
        return f"{d[0].upper() + d[1:]} is the only character in the shot, and appears once.{extra}"

    def part(self, who, summary, shot, sound, cues=None, lead=1.4, **kw):
        p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
        if cues:
            p.update(cues=cues, lead=lead)
        return p

    def say(self, n, who, summary, shot, sound, lead=1.4, **kw):
        """a part where the speaker of part n says its one line; {q} in the shot becomes the quoted line"""
        sp = [w for p, w, t in self.lines if p == n and w != "N"][0].lower()
        return self.part(who, summary, shot.replace("{q}", self.q(n)), sound, cues=[f"p{n:02d}_1_{sp}.wav"],
                         lead=lead, **kw)


def narr_at(lines, at=0.8):
    return {p: at for p, w, t in lines if w == "N"}


def beds(parts, bed_of_sound):
    """dialogue parts get our ambience bed (the clip's own audio is the dialogue track)"""
    return {n: bed_of_sound[parts[n]["sound"]] for n in parts if parts[n].get("cues")}
