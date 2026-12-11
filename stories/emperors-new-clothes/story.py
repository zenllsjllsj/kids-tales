"""Kids Tales — The Emperor's New Clothes, LONG version (~6:48, 50 parts). Hans Christian Andersen (public domain);
original characters and designs. Comedy for ages 5–10: the emperor ends up in a vest and polka-dot shorts (never
naked). Kind ending: he laughs at himself, makes Lily the Royal Truth-Teller, and asks his minister to always tell
him the truth. Outline: outline.md. Storyboard: storyboard.md.
tela lessons built in: empty shots get a "no characters" retention; groups get exact counts and left-to-right
places; two-shots are side views with fixed sides; no mirrors (a reflection is a copy); the empty loom is said to be
empty; crowds are "ordinary townspeople, nobody else wears a crown"; the vest outfit uses a per-part desc."""

SHORT = "enc"
TITLE = "The Emperor's New Clothes"
SUBTITLE = "a fairy tale by Hans Christian Andersen"
MORAL = "Remember: be brave enough to tell the truth!"
OUT_NAME = "the_emperors_new_clothes"

VOICES = {
    "MAX": ("en-GB-RyanNeural", "-12%", "+0Hz", "rubberband=pitch=0.92:formant=preserved"),     # pompous emperor
    "FIZZ": ("en-US-BrianNeural", "-6%", "+0Hz", "rubberband=pitch=1.06:formant=preserved"),    # sly, smooth
    "FUZZ": ("en-US-GuyNeural", "-8%", "+0Hz", "rubberband=pitch=0.9:formant=preserved"),       # gruff, cheeky
    "BEAN": ("en-US-EricNeural", "-4%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),     # nervous minister
    "LILY": ("en-US-AnaNeural", "-6%", "+0Hz", "anull"),                                        # honest girl
}
COLOR = {"N": "&H0000D7FF", "MAX": "&H00D070B0", "FIZZ": "&H0060D060", "FUZZ": "&H0040A0FF",
         "BEAN": "&H00F0B070", "LILY": "&H0050E0FF"}

LINES = [
    # act 1: a vain emperor and two tricksters
    (1, "N", "Once upon a time, in a kingdom of red rooftops, there lived an emperor who loved new clothes."),
    (2, "N", "Emperor Max had a new outfit for every hour of the day!"),
    (3, "MAX", "Bring me something new! Something nobody has ever seen!"),
    (4, "BEAN", "Y-yes, Your Majesty! Right away, Your Majesty!"),
    (5, "N", "One day, two tricksters named Fizz and Fuzz came strolling into town."),
    (6, "FIZZ", "We are the finest weavers in the whole world!"),
    (7, "FUZZ", "Our cloth is magic. Only clever people can see it!"),
    (8, "MAX", "Magic cloth? I must have it! Here, take this gold!"),
    # act 2: the empty loom
    (9, "N", "The tricksters set up a loom, and pretended to weave all day and all night."),
    (10, "N", "They asked for silk and gold thread, and hid every bit of it in their bags."),
    (11, "FUZZ", "Hee hee! Nobody will ever know!"),
    (12, "N", "Meanwhile, the emperor could hardly wait to see his magic cloth."),
    (13, "MAX", "Minister Bean! Go and see how the weaving is going."),
    (14, "N", "Minister Bean looked at the loom... but he saw nothing at all!"),
    (15, "BEAN", "Oh no! Am I not clever? Nobody must find out!"),
    (16, "FIZZ", "Isn't it beautiful? Just look at those colours!"),
    (17, "BEAN", "It's... it's magnificent!"),
    (18, "N", "Then the emperor came to see the cloth for himself."),
    (19, "MAX", "Hmm... I can't see a thing!"),
    (20, "MAX", "Ah... marvellous! Simply marvellous!"),
    # act 3: the fitting
    (21, "N", "The night before the parade, the tricksters snipped the air and sewed with empty needles."),
    (22, "FIZZ", "Arms up, Your Majesty! First, the magic coat!"),
    (23, "FUZZ", "And now the magic cape, as light as a feather!"),
    (24, "MAX", "It's so light, I can hardly feel it!"),
    (25, "N", "Minister Bean clapped and cheered, but nobody said a word about the truth."),
    (26, "N", "And that very night, Fizz and Fuzz tiptoed away with all the gold."),
    # act 4: the parade
    (27, "N", "The next morning, the whole town came out for the grand parade."),
    (28, "N", "Trumpets played, and out marched Emperor Max, proud as a peacock."),
    (29, "MAX", "Make way for my magic new clothes!"),
    (30, "N", "The people gasped. But nobody wanted to look silly."),
    (31, "N", "\"What a beautiful coat!\" they cried. \"What a lovely cape!\""),
    (32, "BEAN", "Wonderful, Your Majesty! Simply wonderful!"),
    (33, "N", "But at the front of the crowd stood a little girl named Lily."),
    (34, "LILY", "But... the emperor is only wearing his vest and shorts!"),
    (35, "N", "Everyone went quiet. Then someone giggled. Then someone laughed."),
    (36, "N", "Soon, the whole town was laughing!"),
    (37, "N", "The emperor looked down, and his face turned as red as a tomato!"),
    (38, "MAX", "Oh my! She's right! There's no magic cloth at all!"),
    (39, "BEAN", "I'm sorry, Your Majesty! I was afraid of looking silly."),
    # act 5: the Royal Truth-Teller
    (40, "N", "The emperor could have been very angry. But instead... he began to laugh!"),
    (41, "MAX", "Ho ho ho! What a silly emperor I have been!"),
    (42, "MAX", "Little girl, you were the only one brave enough to tell the truth."),
    (43, "LILY", "I just said what I could see, Your Majesty."),
    (44, "N", "So the emperor made Lily the kingdom's very first Royal Truth-Teller!"),
    (45, "LILY", "I promise to always tell the truth!"),
    (46, "N", "As for Fizz and Fuzz, their cart broke down, and the gold rolled into the mud!"),
    (47, "N", "From that day on, the emperor only wore clothes he could really see."),
    (48, "MAX", "And Minister Bean, if something is wrong, just tell me!"),
    (49, "BEAN", "Yes, Your Majesty! Um... your crown is on crooked."),
    (50, "N", "It takes courage to tell the truth, even when everyone else stays quiet."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "max": ("Emperor Max, a round jolly cartoon emperor, clean-shaven, with chubby rosy cheeks, a tall golden crown "
            "with red jewels, a long purple velvet robe with white fur trim and gold buttons, standing proudly with "
            "his chin up."),
    "fizz": ("Fizz, a tall skinny cartoon trickster man with a long pointy nose, a thin twirly black moustache, a "
             "tall green top hat and a green patched tailcoat, sly grin, standing."),
    "fuzz": ("Fuzz, a short round cartoon trickster man with a bushy ginger beard, a little orange bowler hat and "
             "an orange checked waistcoat over a white shirt, cheeky grin, standing."),
    "bean": ("Minister Bean, a very tall thin nervous cartoon man with big round glasses, a mostly bald head with "
             "three hairs on top, a long blue minister's coat with a gold chain, holding a scroll, standing."),
    "lily": ("Lily, a 9-year-old cartoon girl with dark brown hair in two braids, freckles, a yellow dress, a green "
             "cardigan and brown boots, standing."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "max": ("Emperor Max, a round jolly clean-shaven cartoon emperor with chubby rosy cheeks, a tall golden crown and "
            "a long purple velvet robe with white fur trim"),
    "fizz": "Fizz, a tall skinny cartoon trickster with a thin twirly black moustache, a tall green top hat and a "
            "green tailcoat",
    "fuzz": "Fuzz, a short round cartoon trickster with a bushy ginger beard, a little orange bowler hat and an "
            "orange checked waistcoat",
    "bean": "Minister Bean, a very tall thin nervous cartoon man with big round glasses and a long blue coat",
    "lily": "Lily, a 9-year-old cartoon girl with two dark brown braids, freckles, a yellow dress and a green cardigan",
}
# from the fitting until the end of the parade the emperor wears only his vest and shorts (and his crown)
VEST = {"max": ("Emperor Max, the same round jolly cartoon emperor, from the very first frame wearing only a plain white "
                "sleeveless cotton undershirt that covers his whole round tummy down to the waistband, baggy red shorts "
                "with white polka dots and white socks, with his tall golden crown on his head")}
VEST_KEEP = (" From the first frame to the last, Max wears only his plain white undershirt, which always covers "
             "his tummy, red polka-dot shorts and white socks with his golden crown, never the purple robe.")
_SHORTD = {"max": "Emperor Max with the golden crown", "fizz": "tall skinny Fizz in the green top hat",
           "fuzz": "short round Fuzz in the orange bowler hat", "bean": "tall thin Minister Bean in round glasses",
           "lily": "Lily, the girl with two brown braids and a yellow dress"}
_NUM = {2: "two", 3: "three", 4: "four"}


def keep(*who, extra=""):
    """exact-count retention for a shot with several characters"""
    names = [_SHORTD[c] for c in who]
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    return (f"Keep everyone the same for the whole clip: exactly {_NUM[len(who)]} main characters, each appearing "
            f"once: {listed}. Never a copy of anyone.{extra}")


EMPTY = ("There are no characters in this shot, only the place itself. Keep the place, light and colours the same "
         "for the whole clip.")
ONE_CROWN = " Nobody else in the shot wears a crown."
EMPTY_HANDS = " The trickster's hands are empty the whole time; he never holds any clothes, cloth or fabric."
CROWD = ("The crowd is ordinary townspeople, grown-ups and children in colourful old-fashioned clothes. Nobody in the "
         "crowd wears a crown, and there is no emperor in this shot. Keep the place and light the same for the whole "
         "clip.")
LOC = {
    "kingdom": ("a cheerful storybook kingdom of red rooftops and a white palace with golden domes on a hill, flags "
                "fluttering in the sunny morning"),
    "dressing": "the emperor's dressing room full of colourful coats, hats and capes on golden racks",
    "throne": "the palace throne room with red carpets, golden pillars, a big golden throne and tall windows",
    "street": "a sunny cobbled town street with colourful timber houses and flower boxes",
    "loom": "the palace weaving room with a big wooden loom by a tall window, baskets of thread on the floor",
    "night": "the palace weaving room at night, lit by flickering candles",
    "backgate": "the palace back gate under a starry moonlit sky",
    "parade": ("the town square decorated with flags and bunting, a long red carpet down the middle, a cheering crowd "
               "behind ropes, bright morning sun"),
    "road": "a muddy country road outside the town, green fields and a cloudy sky",
    "balcony": "the palace balcony with golden railings high above the sunny town square",
}
LOOM_EMPTY = ("The wooden loom is completely empty the whole time: only the bare wooden frame and the bare "
              "strings, with no cloth and no fabric on it at all, and its round wooden rollers are bare dark wood with "
              "nothing rolled on them.")

SHOT = "[Shot 1 | 0.0-8.0s] "


def part(who, summary, shot, sound, cues=None, lead=1.4, **kw):
    p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    return p


def say(n, who, summary, shot, sound, lead=1.4, **kw):
    """a part where the speaker of part n says its one line; {q} in the shot becomes the quoted line"""
    sp = [w for p, w, t in LINES if p == n and w != "N"][0].lower()
    return part(who, summary, shot.replace("{q}", q(n)), sound, cues=[f"p{n:02d}_1_{sp}.wav"], lead=lead, **kw)


PARTS = {
    # ---------------- act 1: a vain emperor and two tricksters ----------------
    1: part([], f"Opening: {LOC['kingdom']}.",
            "Wide establishing shot, slow push-in over the red rooftops of the storybook kingdom towards the white "
            "palace with golden domes on the hill, flags fluttering, birds flying past.",
            "town bells, birds, gentle breeze", retention=EMPTY),
    2: part(["max"], f"In {LOC['dressing']}, the emperor tries on hats.",
            "Medium shot. Emperor Max tries on one fancy hat after another from a golden rack, a feathered hat, a "
            "striped hat, a tall pink hat, striking a proud pose with each one, then puts his golden crown back on.",
            "rustling fabric, a happy hum"),
    3: say(3, ["max"], f"In {LOC['dressing']}, the emperor wants something new.",
           "Medium close-up. Emperor Max flings a coat over his shoulder with a bored sigh, then raises one finger "
           "high in the air. [{c1}] He says grandly: {q}", "palace ambience", lead=1.6),
    4: say(4, ["bean", "max"], f"In {LOC['throne']}, Minister Bean bows nervously.",
           "Medium side two-shot. Tall thin Minister Bean stands on the left and bows again and again, clutching his "
           "scroll, while Emperor Max sits on his big golden throne on the right. [{c1}] Bean says nervously: {q}",
           "palace ambience", lead=1.2, retention=keep("bean", "max")),
    5: part(["fizz", "fuzz"], f"On {LOC['street']}, two tricksters stroll into town.",
            "Wide side view of the sunny cobbled street. Two tricksters stroll side by side from left to right with big "
            "grins, seen from the side: tall skinny Fizz in his green top hat and short round Fuzz in his orange "
            "bowler hat, swinging an empty carpet bag.", "footsteps on cobbles, a whistled tune, town bustle",
            retention=keep("fizz", "fuzz")),
    6: say(6, ["fizz", "fuzz"], f"At the palace gate, the tricksters bow.",
           "Medium side two-shot at the grand golden palace gate. Tall Fizz on the left sweeps off his green top hat "
           "in a deep bow, and short Fuzz on the right bows too. [{c1}] Fizz says: {q}", "palace ambience", lead=1.4,
           retention=keep("fizz", "fuzz")),
    7: say(7, ["fuzz", "max"], f"In {LOC['throne']}, Fuzz tells the emperor about the magic cloth.",
           "Medium side two-shot. Short round Fuzz on the left leans forward and wiggles his fingers like magic; "
           "Emperor Max on his golden throne on the right leans in, eyes wide. [{c1}] Fuzz whispers: {q}",
           "palace ambience", lead=1.2, retention=keep("fuzz", "max")),
    8: say(8, ["max"], f"In {LOC['throne']}, the emperor pays a big bag of gold.",
           "Medium shot. Emperor Max jumps up from his golden throne, clapping his hands with excitement, then holds "
           "out a big jingling bag of gold coins. [{c1}] He says: {q}", "palace ambience", lead=1.2),
    # ---------------- act 2: the empty loom ----------------
    9: part(["fizz", "fuzz"], f"In {LOC['loom']}, the tricksters pretend to weave.",
            "Medium wide shot. Fizz on the left and Fuzz on the right sit at the big wooden loom and pretend to weave "
            "very busily, moving their hands through the air and pushing the empty wooden frame back and forth.",
            "clacking loom, humming", retention=keep("fizz", "fuzz", extra=" " + LOOM_EMPTY)),
    10: part(["fuzz"], f"In {LOC['loom']}, Fuzz hides the silk and gold thread.",
             "Medium shot. Short round Fuzz looks left and right, then stuffs shiny spools of gold thread and rolls "
             "of red silk into his carpet bag, pushing them down and grinning.", "rustling, a sneaky giggle"),
    11: say(11, ["fizz", "fuzz"], f"In {LOC['loom']}, the tricksters giggle.",
            "Medium side two-shot. Fizz on the left and Fuzz on the right lean their heads together behind the bare "
            "wooden loom, covering their mouths and giggling. [{c1}] Fuzz whispers: {q}", "weaving room ambience",
            lead=1.6, retention=keep("fizz", "fuzz", extra=" " + LOOM_EMPTY)),
    12: part(["max"], f"In {LOC['throne']}, the emperor paces impatiently.",
             "Medium wide shot. Emperor Max paces up and down in front of his golden throne with his hands behind his "
             "back, tapping his foot and glancing at the big clock on the wall.", "ticking clock, footsteps"),
    13: say(13, ["max", "bean"], f"In {LOC['throne']}, the emperor sends Minister Bean.",
            "Medium side two-shot. Emperor Max on the left points towards the door; tall Minister Bean on the right "
            "gulps and straightens his round glasses. [{c1}] Max says: {q}", "palace ambience", lead=1.2,
            retention=keep("max", "bean")),
    14: part(["bean"], f"In {LOC['loom']}, Minister Bean sees nothing on the loom.",
             "Medium shot. Minister Bean stands in front of the bare wooden loom and stares at it, leaning closer and "
             "closer, his round glasses sliding down his nose, his eyes getting wider and wider.",
             "quiet room, a nervous gulp", retention=LOOM_EMPTY + " Bean is the only character in the shot."),
    15: say(15, ["bean"], f"In {LOC['loom']}, Minister Bean panics.",
            "Medium close-up. Minister Bean grabs his bald head with both hands, his knees knocking. [{c1}] He "
            "whispers in a panic: {q}", "weaving room ambience", lead=1.0),
    16: say(16, ["bean", "fizz"], f"In {LOC['loom']}, Fizz shows off the invisible cloth.",
            "Medium side two-shot. Minister Bean on the left blinks at the bare loom; tall Fizz on the right sweeps "
            "his hand proudly along the empty frame. [{c1}] Fizz says: {q}", "weaving room ambience", lead=1.4,
            retention=keep("bean", "fizz", extra=" " + LOOM_EMPTY)),
    17: say(17, ["bean"], f"In {LOC['loom']}, Minister Bean pretends.",
            "Medium close-up. Minister Bean stands in front of the bare wooden loom and forces a huge wobbly smile, "
            "nodding quickly, sweat on his forehead. [{c1}] He says: {q}", "weaving room ambience", lead=1.8,
            seed=4017, retention=LOOM_EMPTY + " Bean is the only character in the shot."),
    18: part(["max"], f"In {LOC['loom']}, the emperor arrives to see the cloth.",
             "Medium wide side view. From the very first frame Emperor Max, in his purple robe, is already standing "
             "on the right of the bare wooden loom; he rubs his hands together eagerly and leans in to look at it.",
             "footsteps, an excited hum", seed=4018,
             retention=LOOM_EMPTY + " Max is the only person in the room, and there is exactly one crown in the "
                                    "whole shot. Nobody comes in."),
    19: say(19, ["max"], f"In {LOC['loom']}, the emperor sees nothing.",
            "Medium close-up. Emperor Max stares at the bare loom, his smile freezing, his eyes going wide. He gulps. "
            "[{c1}] He whispers to himself: {q}", "weaving room ambience", lead=1.8),
    20: say(20, ["max"], f"In {LOC['loom']}, the emperor pretends.",
            "Medium close-up. Emperor Max quickly puts on a big fake smile and claps his hands. [{c1}] He says "
            "loudly: {q}", "weaving room ambience", lead=1.4),
    # ---------------- act 3: the fitting ----------------
    21: part(["fizz", "fuzz"], f"In {LOC['night']}, the tricksters snip the air.",
             "Medium wide shot by candlelight. Fizz on the left snips at the empty air with big scissors, and Fuzz on "
             "the right pretends to sew with a needle and no thread, both very serious.", "snip snip, candles",
             retention=keep("fizz", "fuzz")),
    22: say(22, ["fizz", "max"], f"In {LOC['dressing']}, the fitting begins.",
            "Medium side two-shot in the middle of the dressing room, in front of a tall plain wooden screen, far from "
            "the clothes racks. Tall Fizz on the left pinches the empty air between his fingers, pretending to hold up "
            "a coat that is not there; his hands are empty. Emperor Max on the right, in only his white undershirt, "
            "red polka-dot shorts and white socks, lifts his arms up high. [{c1}] Fizz says: {q}", "palace ambience", lead=1.2, desc=VEST,
            retention=keep("fizz", "max", extra=ONE_CROWN + EMPTY_HANDS)),
    23: say(23, ["fuzz", "max"], f"In {LOC['dressing']}, Fuzz adds the invisible cape.",
            "Medium side two-shot in front of a tall plain wooden screen, far from the clothes racks. Short Fuzz on the "
            "left swirls his empty hands through the air around Emperor Max's shoulders, pretending to put on a cape "
            "that is not there; Max on the right, in his white undershirt and red polka-dot shorts, turns slowly. [{c1}] Fuzz says: {q}",
            "palace ambience", lead=1.2, desc=VEST, retention=keep("fuzz", "max", extra=ONE_CROWN + EMPTY_HANDS)),
    24: say(24, ["max"], f"In {LOC['dressing']}, the emperor admires his invisible outfit.",
            "Medium shot. Emperor Max, in his white undershirt, red polka-dot shorts and white socks, twirls on his toes "
            "with his arms out, admiring himself. [{c1}] He says happily: {q}", "palace ambience", lead=1.6,
            desc=VEST, retention="Max is the only character in the shot. There are no mirrors in the room."),
    25: part(["bean"], f"In {LOC['dressing']}, Minister Bean claps nervously.",
             "Medium shot. Minister Bean claps and cheers with a stiff smile, but his eyes keep darting nervously to "
             "one side and he tugs at his collar.", "nervous clapping"),
    26: part(["fizz", "fuzz"], f"At {LOC['backgate']}, the tricksters sneak away with the gold.",
             "Wide side view by moonlight. Fizz and Fuzz tiptoe side by side from left to right through the palace "
             "back gate, seen from the side, each carrying a bulging sack over his shoulder.", "crickets, tiptoes",
             retention=keep("fizz", "fuzz")),
    # ---------------- act 4: the parade ----------------
    27: part([], f"Morning: {LOC['parade']}.",
             "Wide establishing shot of the town square decorated with colourful flags and bunting, a long red carpet "
             "down the middle and a cheering crowd of townspeople waving behind ropes on both sides.",
             "crowd cheering, distant trumpets", retention=CROWD),
    28: part(["max"], f"In {LOC['parade']}, the emperor marches proudly.",
             "Medium wide shot. Emperor Max, in only his white undershirt, red polka-dot shorts and white socks, with his "
             "golden crown, marches proudly from left to right along the red carpet, seen from the side, with his chin up high, the crowd blurred behind the "
             "ropes.", "trumpet fanfare, marching drum", desc=VEST,
             retention="Max is the only one in a crown; the crowd stays behind the ropes, blurred."),
    29: say(29, ["max"], f"In {LOC['parade']}, the emperor announces himself.",
            "Medium close-up. Emperor Max, in his white undershirt with his golden crown, spreads his arms wide and smiles "
            "grandly. [{c1}] He calls out: {q}", "parade ambience", lead=1.2, desc=VEST,
            retention="Max is the only character in focus; nobody else wears a crown."),
    30: part([], f"In {LOC['parade']}, the crowd gasps.",
             "Medium shot of the crowd behind the rope: grown-ups and children in colourful old-fashioned clothes "
             "gasp, cover their mouths and look at each other with wide eyes.", "a loud gasp, then whispers",
             retention=CROWD),
    31: part([], f"In {LOC['parade']}, the crowd pretends to admire the clothes.",
             "Medium shot of the crowd behind the rope. Grown-ups clap politely with big stiff smiles and point, "
             "pretending to admire something wonderful.", "polite clapping, murmurs", retention=CROWD),
    32: say(32, ["bean"], f"In {LOC['parade']}, Minister Bean carries an invisible train.",
            "Medium side view. Minister Bean walks slowly from left to right along the red carpet, bent forward, "
            "holding up nothing at all with both hands at his waist, as if carrying the end of a long invisible cape. "
            "Behind him is only a blurred row of ordinary townspeople in flat caps, bonnets and plain hats behind the "
            "rope. [{c1}] He calls out nervously: {q}", "parade ambience", lead=1.6, seed=4032,
            retention=("Bean is the only main character in the shot. Nobody in the crowd wears a crown; the people "
                       "wear flat caps, bonnets and plain hats.")),
    33: part(["lily"], f"In {LOC['parade']}, Lily climbs onto a crate to see.",
             "Medium shot at the front of the crowd. From the very first frame Lily is already standing on a wooden "
             "crate behind the rope; she rises on tiptoe and peers along the red carpet with a puzzled frown.", "crowd murmurs",
             retention=("Lily is the only girl with two brown braids and a yellow dress, and she appears once. The "
                        "people around her are grown-ups.")),
    34: say(34, ["lily"], f"In {LOC['parade']}, Lily tells the truth.",
            "Medium close-up. Lily, standing on her crate, points along the red carpet and calls out loudly and "
            "clearly. [{c1}] She says: {q}", "parade ambience", lead=1.0,
            retention="Lily is the only girl with two brown braids and a yellow dress, and she appears once. Exactly one girl with braids in the shot."),
    35: part([], f"In {LOC['parade']}, the crowd goes quiet, then giggles.",
             "Medium shot of the crowd behind the rope. Everyone freezes in silence, then a man snorts, a woman "
             "giggles behind her hand, and the giggles spread.", "silence, then giggles", retention=CROWD),
    36: part([], f"In {LOC['parade']}, the whole town laughs.",
             "Wide shot of the crowd on both sides of the red carpet, everyone laughing, holding their tummies and "
             "wiping tears, flags fluttering above.", "the whole crowd laughing", retention=CROWD),
    37: part(["max"], f"In {LOC['parade']}, the emperor turns red.",
             "Medium shot. Emperor Max, in his white undershirt and red polka-dot shorts, slowly looks down at himself, and "
             "his whole face turns bright red as a tomato, his crown wobbling.", "a slide whistle, laughter",
             desc=VEST, retention="Max is the only character in focus; nobody else wears a crown."),
    38: say(38, ["max"], f"In {LOC['parade']}, the emperor realises the truth.",
            "Medium close-up. Emperor Max, red-faced, in his white undershirt, slaps his forehead with his hand. [{c1}] He "
            "says: {q}", "parade ambience", lead=1.0, desc=VEST,
            retention="Max is the only character in focus; nobody else wears a crown."),
    39: say(39, ["bean"], f"In {LOC['parade']}, Minister Bean says sorry.",
            "Medium close-up. Minister Bean takes off his round glasses and bows his head, twisting his hands. "
            "[{c1}] He says: {q}", "parade ambience", lead=1.2),
    # ---------------- act 5: the Royal Truth-Teller ----------------
    40: part(["max"], f"In {LOC['parade']}, the emperor starts to laugh.",
             "Medium shot. Emperor Max, in his white undershirt and red polka-dot shorts, frowns for a moment, then his "
             "mouth twitches, and he bursts into a big belly laugh, holding his tummy.", "a big belly laugh",
             desc=VEST, retention="Max is the only character in focus; nobody else wears a crown."),
    41: say(41, ["max"], f"In {LOC['parade']}, the emperor laughs at himself.",
            "Medium close-up. Emperor Max laughs so hard that his golden crown tips sideways, wiping a happy tear. "
            "[{c1}] He says: {q}", "parade ambience", lead=1.0, desc=VEST,
            retention="Max is the only character in focus; nobody else wears a crown."),
    42: say(42, ["lily", "max"], f"In {LOC['parade']}, the emperor kneels to thank Lily.",
            "Medium side two-shot. Lily stands on the left by her crate; Emperor Max, in his white undershirt and red "
            "polka-dot shorts, kneels on the right so his face is level with hers and smiles kindly. [{c1}] Max "
            "says: {q}", "parade ambience", lead=0.8, desc=VEST, retention=keep("lily", "max", extra=ONE_CROWN)),
    43: say(43, ["lily"], f"In {LOC['parade']}, Lily answers shyly.",
            "Medium close-up. Lily shrugs a little and smiles shyly, twisting one of her braids. [{c1}] She says: {q}",
            "parade ambience", lead=1.4,
            retention="Lily is the only girl with two brown braids and a yellow dress, and she appears once. Exactly one girl with braids in the shot."),
    44: part(["lily", "max"], f"In {LOC['parade']}, the emperor gives Lily a medal.",
             "Medium side two-shot. Emperor Max on the right, in his white undershirt, hangs a shiny gold medal on a red "
             "ribbon around the neck of Lily on the left, and Lily beams with pride.", "cheering, a trumpet",
             desc=VEST, retention=keep("lily", "max", extra=ONE_CROWN)),
    45: say(45, ["lily"], f"In {LOC['parade']}, Lily makes a promise.",
            "Medium close-up. Lily holds up her shiny gold medal on its red ribbon and puts her other hand on her "
            "heart. [{c1}] She says proudly: {q}", "parade ambience", lead=1.2,
            retention="Lily is the only girl with two brown braids and a yellow dress, and she appears once. Exactly one girl with braids in the shot."),
    46: part(["fizz", "fuzz"], f"On {LOC['road']}, the tricksters' cart breaks down.",
             "Wide side view. The tricksters' little wooden cart has lost a wheel and tipped over in the mud; gold "
             "coins and spools of gold thread roll into a big puddle while Fizz on the left and Fuzz on the right sit "
             "in the mud, scratching their heads.", "a splash, a creak, a sad trombone",
             retention=keep("fizz", "fuzz")),
    47: part(["max"], f"In {LOC['throne']}, the emperor wears his robe again.",
             "Medium shot. Emperor Max, back in his purple velvet robe and golden crown, pats the warm robe happily "
             "and sits down on his golden throne with a contented smile.", "palace ambience, a happy sigh"),
    48: say(48, ["max", "bean"], f"In {LOC['throne']}, the emperor asks Bean to always tell the truth.",
            "Medium side two-shot. Emperor Max on the left, on his golden throne, wags a friendly finger at tall "
            "Minister Bean, who stands on the right. [{c1}] Max says: {q}", "palace ambience", lead=1.0,
            retention=keep("max", "bean")),
    49: say(49, ["max", "bean"], f"In {LOC['throne']}, Bean points out the crooked crown.",
            "Medium side two-shot. Minister Bean on the right points shyly at Emperor Max's golden crown, which sits "
            "crooked on his head; Max on the left touches it, then laughs and straightens it. [{c1}] Bean says: {q}",
            "palace ambience", lead=0.8, retention=keep("max", "bean")),
    50: part(["bean", "max", "lily"], f"Ending: on {LOC['balcony']}, everyone waves.",
             "Wide shot on the palace balcony. From left to right, tall Minister Bean, Emperor Max in his purple robe "
             "and golden crown, and Lily with her gold medal stand at the golden railing and wave happily down to the "
             "town below.", "cheering crowd far below, bells, birds",
             retention=keep("bean", "max", "lily")),
}

for _p in PARTS.values():
    if _p.get("desc") is VEST:
        _p["retention"] += VEST_KEEP

NARR_AT = {p: 0.8 for p, w, t in LINES if w == "N"}
_BED = {"palace ambience": "palace_bed", "weaving room ambience": "room_bed", "parade ambience": "parade_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "palace_bed": (24.0, "field recording of a large quiet palace hall, soft echo, distant birds outside tall "
                         "windows, calm continuous ambience"),
    "room_bed": (24.0, "field recording of a quiet wooden room in an old castle, a clock ticking softly, faint "
                       "birdsong outside, calm continuous ambience"),
    "parade_bed": (24.0, "field recording of a big friendly crowd in a town square, gentle murmuring and "
                         "excited chatter, flags flapping in the wind, calm continuous ambience"),
}
MUSIC = {
    "theme": (40, "pompous funny royal children's music, brass fanfare, tuba, pizzicato strings and glockenspiel, "
                  "a vain emperor, storybook comedy, instrumental, medium tempo"),
    "trick": (65, "sly sneaky children's music, clarinet, bassoon, pizzicato strings and woodblock, two tricksters "
                  "with a plan, storybook comedy, instrumental, medium tempo"),
    "loom": (80, "comic suspense children's music, pizzicato strings, bassoon, tiptoe xylophone, a nervous secret, "
                 "storybook comedy, instrumental, medium tempo"),
    "fitting": (58, "silly elegant children's music, harpsichord, flute and pizzicato strings, a fancy fitting, "
                    "storybook comedy, instrumental, medium tempo"),
    "parade": (88, "funny proud marching band music for children, trumpets, snare drum, tuba and cymbals, a grand "
                   "parade, storybook comedy, instrumental, march tempo"),
    "truth": (120, "warm happy children's music, acoustic guitar, flute, glockenspiel and strings, laughter and a "
                   "kind ending, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "trick": 5, "loom": 12, "fitting": 21, "parade": 27, "truth": 37}

POST = {
    "title": "The Emperor's New Clothes 👑😂 | Full Bedtime Story for Kids | Tell the Truth",
    "hook": ("Emperor Max loves new clothes more than anything! 👑 So when two tricksters, Fizz and Fuzz, promise "
             "him MAGIC cloth that only clever people can see, he pays them a big bag of gold. 💰 There's just one "
             "problem... nobody can see the cloth, and nobody dares to say so! At the grand parade, the emperor "
             "marches out in his vest and polka-dot shorts, until one brave little girl tells the truth. 😂\n"
             "A long, funny 3D animated fairy tale with read-along English subtitles and a kind ending: the emperor "
             "laughs at himself and makes Lily the Royal Truth-Teller."),
    "lesson": "be brave enough to tell the truth, even when everyone else stays quiet.",
    "ages": "5–10",
    "based_on": ('Based on "The Emperor\'s New Clothes" by Hans Christian Andersen (public domain), retold with '
                 "original characters."),
    "chapters": {1: "An emperor who loved new clothes", 5: "Fizz and Fuzz", 9: "The empty loom",
                 21: "The magic fitting", 27: "The grand parade", 33: "Lily tells the truth",
                 40: "The Royal Truth-Teller"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องชุดใหม่ของพระราชา ข้อคิด: กล้าพูดความจริง แม้คนอื่นจะเงียบกันหมด"),
    "hashtags": ["emperorsnewclothes", "bedtimestory", "kidsstory", "fairytale", "andersen", "readalong"],
    "tags": ["the emperor's new clothes", "emperors new clothes story", "hans christian andersen",
             "story about honesty", "bedtime stories for kids", "fairy tales for kids", "stories with moral",
             "read along story", "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน",
             "ชุดใหม่ของพระราชา"],
    "thumb": "Emperor Max marching in his vest and polka-dot shorts (scene 28), big text \"MAGIC CLOTHES?!\"",
    "video": "the_emperors_new_clothes_tela.mp4",
}
