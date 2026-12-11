"""Kids Tales — The Elves and the Shoemaker, LONG version (~6:50, 50 parts). Brothers Grimm (public domain); original
characters. Storyboard: storyboard.md. The elves wear thin patched clothes (not bare); the gift is warm new clothes.
Kind ending: both sides say thank you, and every Christmas the Hobbs leave two cookies.
The 2-minute version is kept as story_2min.py.bak (+ storyboard_2min.md, audio/lines_2min).
tela lessons built in: the tiny elves never share a shot with the big humans (the small character got twins in
lion-mouse); the elves are already on the bench (no "climbs onto"); no signs, notes or labels (H3 writes on them);
accessories are named in the shot; after the gift the elves use a per-part "desc" (same face, new clothes)."""

SHORT = "es"
TITLE = "The Elves and the Shoemaker"
SUBTITLE = "a fairy tale from the Brothers Grimm"
MORAL = "Remember: when someone helps you, say thank you!"
OUT_NAME = "the_elves_and_the_shoemaker"

VOICES = {
    "HOBB": ("en-GB-RyanNeural", "-22%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),   # kind old shoemaker
    "MRSHOBB": ("en-US-JennyNeural", "-14%", "+0Hz", "anull"),                                 # cheerful wife
    "TIP": ("en-US-AnaNeural", "-4%", "+0Hz", "rubberband=pitch=1.25:formant=shifted"),         # tiny elf, red hair
    "TAP": ("en-GB-MaisieNeural", "-4%", "+0Hz", "rubberband=pitch=1.3:formant=shifted"),       # tiny elf, blond
}
COLOR = {"N": "&H0000D7FF", "HOBB": "&H0060A0D0", "MRSHOBB": "&H00B469FF", "TIP": "&H0032CD32", "TAP": "&H00F0B070"}

LINES = [
    # act 1: the poor, kind shoemaker
    (1, "N", "In a snowy little town lived a kind old shoemaker named Mr. Hobb."),
    (2, "HOBB", "Only three coins left, and one last piece of leather."),
    (3, "MRSHOBB", "Never mind, dear. We still have each other."),
    (4, "N", "Times were hard, but Mr. and Mrs. Hobb were always kind."),
    (5, "HOBB", "Here you go, little friend. Stay warm."),
    (6, "N", "That night, he cut his very last leather into shoe pieces."),
    (7, "HOBB", "I'll sew these shoes in the morning."),
    (8, "N", "Then the little shop was dark and quiet... or was it?"),
    # act 2: the magic shoes
    (9, "HOBB", "Goodness me! What's this?"),
    (10, "HOBB", "Not one stitch out of place!"),
    (11, "MRSHOBB", "Who made these beautiful shoes?"),
    (12, "N", "Soon a fine lady came in, and the shoes fit her perfectly!"),
    (13, "N", "She paid so much that Mr. Hobb could buy leather for two more pairs."),
    (14, "HOBB", "Two pairs to sew tomorrow. Goodnight, little shop!"),
    (15, "N", "All night long, the snow fell softly on the little shop."),
    (16, "HOBB", "It happened again!"),
    (17, "N", "A farmer bought the strong boots. He stamped and laughed with joy."),
    (18, "HOBB", "Now we can buy leather for four pairs!"),
    (19, "N", "Night after night, the shoes were always finished by morning."),
    (20, "N", "Even little Rosie got shiny red shoes for the Christmas party."),
    (21, "N", "Soon the little shop was the busiest shop in town."),
    (22, "MRSHOBB", "But who is helping us, I wonder?"),
    (23, "MRSHOBB", "Let's stay up tonight and see who it is!"),
    (24, "HOBB", "Yes! We'll hide behind the curtain."),
    # act 3: the secret
    (25, "N", "So that night, they hid behind the curtain, and waited, and waited."),
    (26, "N", "Mr. Hobb was so sleepy, he nearly fell asleep!"),
    (27, "N", "Then, at midnight, something tiny came in under the door."),
    (28, "TAP", "Shh! Everyone's fast asleep."),
    (29, "TIP", "Leather! Let's get to work!"),
    (30, "N", "Stitch, stitch! Hammer, hammer! The elves worked super fast!"),
    (31, "TAP", "Snip and stitch, and tap and sew! The shoes are done, and off we go!"),
    (32, "MRSHOBB", "Elves! Two tiny little elves!"),
    (33, "TIP", "Achoo! Brrr! It's so cold tonight."),
    (34, "TAP", "Hurry, before the sun comes up!"),
    (35, "MRSHOBB", "Oh! Their little clothes are so thin and torn."),
    # act 4: the gift
    (36, "HOBB", "They helped us so much. Let's make them a gift!"),
    (37, "N", "Mrs. Hobb knitted two tiny coats, two tiny scarves and two tiny hats."),
    (38, "HOBB", "The tiniest shoes I ever made!"),
    (39, "MRSHOBB", "Look! It's no bigger than my hand!"),
    (40, "N", "On Christmas Eve, they laid the gifts on the bench instead of leather."),
    (41, "MRSHOBB", "Shh! Here they come!"),
    # act 5: thank you
    (42, "TIP", "What's this? There's no leather!"),
    (43, "TAP", "Clothes! Tiny clothes, just for us!"),
    (44, "N", "They put on their new coats, hats and shoes. Warm at last!"),
    (45, "TIP", "Look how fine we are!"),
    (45, "TAP", "Warm and cosy, near and far!"),
    (46, "TIP", "Thank you!"),
    (46, "TAP", "Thank you, whoever you are!"),
    (47, "HOBB", "And thank you, little friends."),
    (48, "N", "And the happy elves danced away into the snowy night."),
    (49, "N", "The elves never came back, but the shop stayed busy ever after."),
    (50, "N", "And every Christmas, the Hobbs left two cookies, just to say thank you."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "hobb": ("Mr. Hobb the shoemaker, a kind old cartoon man with round glasses, a white moustache, rosy cheeks, a "
             "white shirt with rolled sleeves and a brown leather apron, standing."),
    "mrshobb": ("Mrs. Hobb, a round cheerful old cartoon woman with a grey hair bun, rosy cheeks, a green dress and a "
                "knitted cream shawl, standing."),
    "elves": ("two tiny cartoon elves standing side by side, thumb-sized, pointy ears, rosy cheeks, big shiny eyes, "
              "messy hair, wearing thin patched brown tunics, bare feet, one with red hair and one with blond hair."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "hobb": ("Mr. Hobb, a kind old shoemaker with round glasses, a white moustache, a white shirt with rolled sleeves "
             "and a brown leather apron"),
    "mrshobb": "Mrs. Hobb, a round cheerful old woman with a grey hair bun, a green dress and a cream knitted shawl",
    "elves": ("Tip and Tap, two tiny thumb-sized elves standing side by side, with pointy ears and rosy cheeks, Tip "
              "with spiky red hair and Tap with messy blond hair, both in thin patched brown tunics and bare feet"),
}
ELVES_NEW = {"elves": ("Tip and Tap, two tiny thumb-sized elves standing side by side, with pointy ears and rosy "
                       "cheeks, Tip with spiky red hair in a little red knitted coat and Tap with messy blond hair in "
                       "a little green knitted coat, both with striped scarves, tiny brown leather shoes and pointy "
                       "knitted hats on their heads, Tip's hat red and Tap's hat green")}
ELF_KEEP = ("Keep both elves' faces, hair colours and clothes exactly the same for the whole clip. Exactly two tiny "
            "elves are in the scene, side by side: Tip with red hair and Tap with blond hair; never a third elf and "
            "never a copy of either.")
LOC = {
    "street": "a snowy little old town street at night with warm glowing windows",
    "shop": ("a tiny cosy shoemaker's workshop with a wooden workbench, leather pieces, tools, shelves of shoes, a "
             "long red curtain in the corner and a frosty window"),
    "fireside": ("the cosy back room of the shoemaker's shop with a crackling fireplace, two armchairs and holly for "
                 "Christmas"),
}

SHOT = "[Shot 1 | 0.0-8.0s] "


def elves(n, summary, shot, sound="night ambience", cues=None, lead=1.4, new=False, **kw):
    p = {"who": ["elves"], "summary": summary, "shot": SHOT + shot, "sound": sound, "retention": kw.pop(
        "retention", ELF_KEEP), **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    if new:
        p["desc"] = ELVES_NEW
    return p


PARTS = {
    # ---------------- act 1: the poor, kind shoemaker ----------------
    1: {"who": [], "summary": f"Opening: {LOC['street']}.",
        "shot": (SHOT + "Wide establishing shot of a snowy little old town street at night, snow falling softly, "
                 "warm lamplight glowing in the windows; the camera slowly glides down the empty, quiet street."),
        "sound": "soft winter wind, distant church bell, snow crunching"},
    2: {"who": ["hobb"], "summary": f"In {LOC['shop']} in the evening, Mr. Hobb has almost nothing left.",
        "shot": (SHOT + "Medium shot, candlelight. Mr. Hobb, in his round glasses and brown leather apron, sits at his "
                 "wooden workbench, counts three small coins on his palm and looks sadly at one small piece of "
                 "brown leather. [{c1}] He sighs and says: " + q(2)),
        "sound": "night ambience", "cues": ["p02_1_hobb.wav"], "lead": 1.6},
    3: {"who": ["mrshobb"], "summary": f"In {LOC['shop']} in the evening, Mrs. Hobb cheers him up.",
        "shot": (SHOT + "Medium close-up, candlelight. Mrs. Hobb, in her green dress and cream knitted shawl, holds a "
                 "steaming bowl of soup in both hands and smiles warmly. [{c1}] She says kindly: " + q(3)),
        "sound": "night ambience", "cues": ["p03_1_mrshobb.wav"], "lead": 1.2},
    4: {"who": ["hobb", "mrshobb"], "summary": f"In {LOC['shop']}, the old couple share a small supper.",
        "shot": (SHOT + "Medium two-shot, candlelight. Mr. and Mrs. Hobb sit side by side at a small wooden table, "
                 "sharing one small bowl of soup and one piece of bread, smiling at each other."),
        "sound": "spoons clinking softly, a crackling candle, soft wind outside"},
    5: {"who": ["hobb"], "summary": f"In {LOC['shop']}, Mr. Hobb shares his bread with a cold little robin.",
        "shot": (SHOT + "Medium shot. A tiny shivering robin sits on the snowy sill outside the frosty window. Mr. "
                 "Hobb, in his round glasses, opens the window a little and sprinkles bread crumbs on the sill. "
                 "[{c1}] He says gently: " + q(5)),
        "sound": "night ambience", "cues": ["p05_1_hobb.wav"], "lead": 2.6},
    6: {"who": ["hobb"], "summary": f"In {LOC['shop']} at night, Mr. Hobb cuts his very last leather.",
        "shot": (SHOT + "Medium shot, candlelight. Mr. Hobb, in his round glasses and brown leather apron, carefully "
                 "cuts the last piece of brown leather into shoe pieces with big scissors and lays them out neatly "
                 "on the workbench."),
        "sound": "scissors snipping leather, a crackling candle, soft wind"},
    7: {"who": ["hobb"], "summary": f"In {LOC['shop']} at night, Mr. Hobb goes to bed.",
        "shot": (SHOT + "Medium shot, candlelight. Mr. Hobb stretches his arms and gives a big yawn. [{c1}] He says: "
                 + q(7) + " Then he blows out the candle and the workshop turns dark blue in the moonlight."),
        "sound": "night ambience", "cues": ["p07_1_hobb.wav"], "lead": 1.8},
    8: {"who": [], "summary": f"In {LOC['shop']} at midnight, the cut leather waits on the workbench.",
        "shot": (SHOT + "Close shot of the wooden workbench in blue moonlight: the cut leather pieces lie neatly next "
                 "to a needle, thread and a little hammer. The camera slowly pushes in as snow drifts past the "
                 "frosty window. No characters in the shot."),
        "sound": "deep quiet, soft wind, a faint magical tinkle"},
    # ---------------- act 2: the magic shoes ----------------
    9: {"who": ["hobb"], "summary": f"Morning in {LOC['shop']}: a perfect pair of shoes stands on the workbench.",
        "shot": (SHOT + "Medium shot, bright morning light. Mr. Hobb, in his round glasses and brown leather apron, "
                 "walks up to the workbench, stops, and his eyes go wide: a perfect pair of shiny brown shoes stands "
                 "on the bench. [{c1}] He gasps: " + q(9)),
        "sound": "shop ambience", "cues": ["p09_1_hobb.wav"], "lead": 2.8},
    10: {"who": ["hobb"], "summary": f"In {LOC['shop']}, Mr. Hobb admires the tiny perfect stitches.",
         "shot": (SHOT + "Close-up. Mr. Hobb holds one shiny brown shoe up to his round glasses and turns it slowly, "
                  "amazed at the tiny neat stitches. [{c1}] He says: " + q(10)),
         "sound": "shop ambience", "cues": ["p10_1_hobb.wav"], "lead": 2.0},
    11: {"who": ["mrshobb"], "summary": f"In {LOC['shop']}, Mrs. Hobb sees the shoes.",
         "shot": (SHOT + "Medium shot, morning light. Mrs. Hobb, in her green dress and cream knitted shawl, hurries "
                  "in and claps both hands to her rosy cheeks. [{c1}] She asks: " + q(11)),
         "sound": "shop ambience", "cues": ["p11_1_mrshobb.wav"], "lead": 2.0},
    12: {"who": ["hobb"], "summary": f"In {LOC['shop']}, a fine lady buys the shoes.",
         "shot": (SHOT + "Medium shot. A smiling lady in a blue coat and a feathered hat sits on a stool, slips on "
                  "the shiny brown shoes, then stands up and twirls happily while Mr. Hobb, in his brown leather "
                  "apron, watches and beams."),
         "sound": "shop door bell tinkling, happy laughter"},
    13: {"who": ["hobb"], "summary": f"In {LOC['shop']}, Mr. Hobb is paid in gold coins.",
         "shot": (SHOT + "Close-up. Shiny gold coins drop one by one into Mr. Hobb's open hands; he looks at them, "
                  "then grins from ear to ear behind his round glasses."),
         "sound": "coins clinking, a happy gasp"},
    14: {"who": ["hobb"], "summary": f"In {LOC['shop']} at night, Mr. Hobb cuts leather for two pairs.",
         "shot": (SHOT + "Medium shot, candlelight. Mr. Hobb, in his brown leather apron, lays out leather pieces for "
                  "two pairs of shoes on the workbench and pats them. [{c1}] He yawns and says: " + q(14)),
         "sound": "night ambience", "cues": ["p14_1_hobb.wav"], "lead": 1.8},
    15: {"who": [], "summary": "Night falls over the snowy little town, then dawn comes.",
         "shot": (SHOT + "Wide shot over the snowy rooftops of the little town at night, snow falling softly, the "
                  "chimneys smoking gently; slowly the sky turns pink and gold with the dawn."),
         "sound": "soft wind, falling snow, a rooster far away at the end"},
    16: {"who": ["hobb", "mrshobb"], "summary": f"Morning in {LOC['shop']}: two perfect pairs of shoes.",
         "shot": (SHOT + "Medium two-shot, morning light. Two perfect pairs of shiny shoes stand on the workbench. "
                  "[{c1}] Mr. Hobb throws up his hands and laughs: " + q(16) + " Mrs. Hobb claps her hands and "
                  "laughs too."),
         "sound": "shop ambience", "cues": ["p16_1_hobb.wav"], "lead": 1.6},
    17: {"who": ["hobb"], "summary": f"In {LOC['shop']}, a jolly farmer buys strong boots.",
         "shot": (SHOT + "Medium shot. A big jolly farmer with a red beard pulls on strong new brown boots, stamps "
                  "his feet on the wooden floor and laughs, while Mr. Hobb, in his brown leather apron, nods "
                  "proudly."),
         "sound": "boots stamping on wood, hearty laughter, shop door bell"},
    18: {"who": ["hobb"], "summary": f"In {LOC['shop']}, Mr. Hobb is overjoyed.",
         "shot": (SHOT + "Medium shot. Mr. Hobb, in his round glasses and brown leather apron, drops gold coins into "
                  "a glass jar on the shelf. [{c1}] He cheers: " + q(18) + " and does a happy little dance."),
         "sound": "shop ambience", "cues": ["p18_1_hobb.wav"], "lead": 1.2},
    19: {"who": [], "summary": f"Night after night in {LOC['shop']}, the leather becomes shoes.",
         "shot": (SHOT + "Close shot of the wooden workbench in blue moonlight with rows of leather pieces waiting. "
                  "Time-lapse: the moonlight slides across the bench and the leather pieces become rows of finished "
                  "shiny shoes. No characters in the shot."),
         "sound": "soft wind, a faint magical tinkle, a clock ticking"},
    20: {"who": ["hobb"], "summary": f"In {LOC['shop']}, a little girl gets red dancing shoes.",
         "shot": (SHOT + "Medium shot. A little girl in a red coat and a woolly hat puts on shiny red shoes and "
                  "dances in a circle on the wooden floor, while Mr. Hobb, in his round glasses, claps along."),
         "sound": "giggles, tapping shoes, shop door bell"},
    21: {"who": ["hobb"], "summary": f"In {LOC['shop']}, the shop is full of happy customers.",
         "shot": (SHOT + "Medium shot. Mr. Hobb, in his brown leather apron, stands behind his wooden counter and "
                  "cheerfully hands parcels wrapped in plain brown paper to happy customers in winter coats, waving "
                  "goodbye."),
         "sound": "busy shop chatter, the shop door bell ringing again and again"},
    22: {"who": ["mrshobb"], "summary": f"In {LOC['fireside']}, Mrs. Hobb wonders who is helping.",
         "shot": (SHOT + "Medium shot. Mrs. Hobb, in her green dress and cream knitted shawl, hangs holly over the "
                  "fireplace, then stops, taps her chin and looks around, puzzled. [{c1}] She says: " + q(22)),
         "sound": "fire ambience", "cues": ["p22_1_mrshobb.wav"], "lead": 2.6},
    23: {"who": ["hobb", "mrshobb"], "summary": f"In {LOC['fireside']}, Mrs. Hobb has an idea.",
         "shot": (SHOT + "Medium two-shot by the fire. Mr. and Mrs. Hobb sit side by side in two armchairs. Mrs. "
                  "Hobb's face lights up and she lifts one finger. [{c1}] She says: " + q(23)),
         "sound": "fire ambience", "cues": ["p23_1_mrshobb.wav"], "lead": 1.6},
    24: {"who": ["hobb"], "summary": f"In {LOC['fireside']}, Mr. Hobb loves the plan.",
         "shot": (SHOT + "Medium close-up by the fire. Mr. Hobb grins behind his round glasses, rubs his hands "
                  "together and nods eagerly. [{c1}] He whispers: " + q(24)),
         "sound": "fire ambience", "cues": ["p24_1_hobb.wav"], "lead": 1.6},
    # ---------------- act 3: the secret ----------------
    25: {"who": ["hobb", "mrshobb"], "summary": f"At night in {LOC['shop']}, the couple hide behind the curtain.",
         "shot": (SHOT + "Medium shot, one small candle. Mr. and Mrs. Hobb tiptoe behind the long red curtain in the "
                  "corner of the workshop, blow out the candle and peek out side by side through the gap."),
         "sound": "tiptoeing footsteps, a candle being blown out, quiet night"},
    26: {"who": ["hobb"], "summary": f"Behind the red curtain in {LOC['shop']}, Mr. Hobb gets sleepy.",
         "shot": (SHOT + "Close-up in the dark behind the red curtain. Mr. Hobb's eyes slowly close, his head nods "
                  "down and his round glasses slide down his nose, then he jerks awake and pushes them back up."),
         "sound": "soft snoring, a clock ticking"},
    27: {"who": [], "summary": f"At midnight in {LOC['shop']}, a glow shines under the front door.",
         "shot": (SHOT + "Low close shot of the bottom of the shop's wooden front door in blue moonlight. A soft "
                  "golden glow shines through the gap under the door and a puff of snowflakes swirls in. No "
                  "characters in the shot."),
         "sound": "a far-away clock striking twelve, a tiny magical tinkle, wind"},
    28: elves(28, f"At midnight in {LOC['shop']}, two tiny elves tiptoe in.",
              "Low angle close to the wooden floor in moonlight. Tip and Tap tiptoe side by side across the "
              "floorboards towards the camera, shaking snow from their hair and rubbing their cold little arms. "
              "[{c1}] Tap whispers: " + q(28), cues=["p28_1_tap.wav"], lead=3.0),
    29: elves(29, f"On the workbench in {LOC['shop']}, the elves find the leather.",
              "Close shot on top of the wooden workbench in moonlight. Tip and Tap stand side by side next to the "
              "leather shoe pieces, which are bigger than they are. Tip claps his hands. [{c1}] He says: " + q(29),
              cues=["p29_1_tip.wav"], lead=1.8),
    30: elves(30, f"On the workbench in {LOC['shop']}, the elves work super fast.",
              "Close shot on the workbench in moonlight. Tip and Tap work side by side super fast: Tip pulls a needle "
              "and thread through the leather and Tap taps the leather with a tiny elf-sized hammer held in both of "
              "his own little hands, sparkles of moonlight flashing.",
              sound="tiny fast hammering, quick stitching, happy humming"),
    31: elves(31, f"On the workbench in {LOC['shop']}, Tap sings while they sew.",
              "Medium close-up on the workbench. Tip and Tap stand side by side by a half-finished shoe, sewing and "
              "bobbing their heads to the beat. [{c1}] Tap sings: " + q(31), cues=["p31_1_tap.wav"], lead=0.8),
    32: {"who": ["hobb", "mrshobb"], "summary": f"Behind the red curtain in {LOC['shop']}, the couple see the elves.",
         "shot": (SHOT + "Close two-shot in the dark behind the red curtain. Mr. and Mrs. Hobb peek out side by side, "
                  "eyes wide; Mrs. Hobb covers her mouth with her hands. [{c1}] She whispers: " + q(32)),
         "sound": "night ambience", "cues": ["p32_1_mrshobb.wav"], "lead": 1.8},
    33: elves(33, f"On the workbench in {LOC['shop']}, the elves shiver with cold.",
              "Medium close-up on the workbench. Tip and Tap stand side by side in their thin patched tunics. "
              "[{c1}] Tip sneezes and says: " + q(33) + " Both of them shiver and hug themselves.",
              cues=["p33_1_tip.wav"], lead=1.4),
    34: elves(34, f"On the workbench in {LOC['shop']}, the elves finish and hurry away.",
              "Close shot on the workbench in the blue light before dawn. Tip and Tap stand side by side next to a "
              "neat row of finished shiny shoes. Tap points to the window. [{c1}] He says: " + q(34) + " and they "
              "both hop down out of the frame.", cues=["p34_1_tap.wav"], lead=1.4),
    35: {"who": ["mrshobb"], "summary": f"Behind the red curtain in {LOC['shop']}, Mrs. Hobb feels sorry for them.",
         "shot": (SHOT + "Close-up behind the red curtain in the early morning light. Mrs. Hobb holds her cream "
                  "knitted shawl close, her eyes full of kindness and worry. [{c1}] She whispers sadly: " + q(35)),
         "sound": "night ambience", "cues": ["p35_1_mrshobb.wav"], "lead": 1.4},
    # ---------------- act 4: the gift ----------------
    36: {"who": ["hobb"], "summary": f"In {LOC['shop']} in the morning, Mr. Hobb has an idea.",
         "shot": (SHOT + "Medium close-up, morning light. Mr. Hobb smiles warmly behind his round glasses and lifts "
                  "one finger with an idea. [{c1}] He says: " + q(36)),
         "sound": "shop ambience", "cues": ["p36_1_hobb.wav"], "lead": 1.2},
    37: {"who": ["mrshobb"], "summary": f"In {LOC['fireside']}, Mrs. Hobb knits tiny clothes.",
         "shot": (SHOT + "Medium shot by the fire. Mrs. Hobb, in her cream knitted shawl, sits in her armchair "
                  "knitting quickly with two long needles; a tiny red knitted coat and a tiny green knitted coat lie "
                  "finished on her lap."),
         "sound": "clicking knitting needles, a crackling fire"},
    38: {"who": ["hobb"], "summary": f"In {LOC['shop']}, Mr. Hobb makes the tiniest shoes.",
         "shot": (SHOT + "Close-up at the workbench by candlelight. Mr. Hobb holds out his open hand towards the "
                  "camera; on his palm stands a tiny pair of shiny brown leather shoes, each one no bigger than his "
                  "thumb. He smiles at them through his round glasses. [{c1}] He chuckles and says: "
                  + q(38)),
         "sound": "night ambience", "cues": ["p38_1_hobb.wav"], "lead": 2.0},
    39: {"who": ["mrshobb"], "summary": f"In {LOC['fireside']}, Mrs. Hobb shows a tiny coat.",
         "shot": (SHOT + "Medium close-up by the fire. Mrs. Hobb holds up a tiny red knitted coat on the palm of one "
                  "hand and giggles. [{c1}] She says: " + q(39)),
         "sound": "fire ambience", "cues": ["p39_1_mrshobb.wav"], "lead": 1.6},
    40: {"who": ["hobb", "mrshobb"], "summary": f"On Christmas Eve in {LOC['shop']}, the gifts are laid out.",
         "shot": (SHOT + "Medium two-shot by candlelight. Mr. and Mrs. Hobb carefully lay a tiny red knitted coat, a "
                  "tiny green knitted coat, two striped scarves, a red and a green pointy knitted hat and two pairs "
                  "of tiny brown shoes in a neat row on the workbench, next to a plate with two cookies, and smile "
                  "at each other."),
         "sound": "soft rustling, a Christmas bell far away, quiet night"},
    41: {"who": ["hobb", "mrshobb"], "summary": f"Behind the red curtain in {LOC['shop']}, they wait again.",
         "shot": (SHOT + "Close two-shot in the dark behind the red curtain. Mr. and Mrs. Hobb peek out side by side, "
                  "holding hands; Mrs. Hobb puts a finger to her lips. [{c1}] She whispers: " + q(41)),
         "sound": "night ambience", "cues": ["p41_1_mrshobb.wav"], "lead": 2.0},
    # ---------------- act 5: thank you ----------------
    42: elves(42, f"On the workbench in {LOC['shop']}, the elves find the gifts.",
              "Close shot on the workbench in moonlight. Tip and Tap stand side by side and stare at a neat row of "
              "gifts: a tiny red knitted coat, a tiny green knitted coat, two striped scarves, a red and a green "
              "pointy knitted hat and two pairs of tiny brown shoes. Tip scratches his red hair. [{c1}] He says: " + q(42),
              cues=["p42_1_tip.wav"], lead=1.8),
    43: elves(43, f"On the workbench in {LOC['shop']}, the elves see the clothes are for them.",
              "Medium close-up on the workbench. Tap holds up a tiny green knitted coat, eyes shining, and Tip "
              "gasps beside him. [{c1}] Tap cries: " + q(43), cues=["p43_1_tap.wav"], lead=1.6),
    44: elves(44, f"On the workbench in {LOC['shop']}, the elves put on their new clothes.",
              "Medium shot on the workbench in warm candle glow. Tip pulls on a little red knitted coat and Tap a "
              "little green knitted coat; they wrap striped scarves round their necks, put on pointy knitted hats "
              "and tiny brown shoes, then turn around to show off.",
              sound="soft rustling, happy giggles, a tiny jingle",
              retention=("Keep both elves' faces and hair colours exactly the same for the whole clip. Exactly two "
                         "tiny elves are in the scene, side by side: Tip with red hair and Tap with blond hair; "
                         "never a third elf and never a copy of either.")),
    45: elves(45, f"On the workbench in {LOC['shop']}, the elves dance in their new clothes.",
              "Medium shot on the workbench. Tip and Tap dance and jump side by side in their new knitted coats, "
              "scarves and hats. [{c1}] Tip sings: " + q(45) + " [{c2}] Tap sings: " + q(45, 1),
              cues=["p45_1_tip.wav", "p45_2_tap.wav"], lead=0.8, gap=0.35, new=True),
    46: elves(46, f"On the workbench in {LOC['shop']}, the elves say thank you.",
              "Medium close-up on the workbench. Tip and Tap, side by side in their new knitted coats, with their "
              "pointy knitted hats on their heads from the very first frame, put their hands on their hearts and bow towards the room. [{c1}] Tip says: " + q(46) + " [{c2}] Tap "
              "says: " + q(46, 1), cues=["p46_1_tip.wav", "p46_2_tap.wav"], lead=1.4, gap=0.4, new=True),
    47: {"who": ["hobb", "mrshobb"], "summary": f"Behind the red curtain in {LOC['shop']}, the couple say thank you too.",
         "shot": (SHOT + "Close two-shot behind the red curtain. Mr. and Mrs. Hobb smile with happy tears in their "
                  "eyes and wave gently. [{c1}] Mr. Hobb whispers: " + q(47)),
         "sound": "night ambience", "cues": ["p47_1_hobb.wav"], "lead": 1.6},
    48: elves(48, "Outside in the snowy little town at night, the elves dance away in the snow.",
              "Wide shot of the snowy street at night. Tip and Tap, in their new red and green knitted coats, with "
              "pointy knitted hats on their heads, dance side by side along the snowy cobblestones, past warm glowing "
              "windows, and wave back over their shoulders.", sound="soft winter wind, tiny happy giggles, jingling bells", new=True),
    49: {"who": ["hobb", "mrshobb"], "summary": "On a bright Christmas morning, the Hobbs wave to their happy customers.",
         "shot": (SHOT + "Medium two-shot from outside, framed tightly on the open wooden doorway with a holly wreath "
                  "on the door, bright Christmas morning. Mr. and Mrs. Hobb stand side by side in the doorway, "
                  "waving and smiling as snowflakes fall."),
         "sound": "church bells, happy chatter, snow crunching"},
    50: {"who": ["hobb", "mrshobb"], "summary": f"Every Christmas night in {LOC['shop']}, two cookies wait by the window.",
         "shot": (SHOT + "Medium two-shot by the frosty window at night. Mr. and Mrs. Hobb place a little plate with "
                  "two cookies on the window sill, smile at each other and hug as snow falls softly outside."),
         "sound": "soft wind, a gentle crackling fire, a far-away Christmas bell"},
}

NARR_AT = {1: 0.8, 4: 1.0, 6: 1.0, 8: 1.0, 12: 0.8, 13: 0.8, 15: 1.0, 17: 0.8, 19: 0.8, 20: 0.8, 21: 0.8, 25: 0.8,
           26: 1.0, 27: 1.2, 30: 0.8, 37: 0.8, 40: 0.8, 44: 0.8, 48: 0.8, 49: 0.8, 50: 0.8}
_BED = {"shop ambience": "shop_bed", "night ambience": "night_bed", "fire ambience": "fire_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "shop_bed": (24.0, "quiet cosy old workshop in the morning, a clock ticking softly, faint muffled town sounds "
                       "outside, calm continuous ambience"),
    "night_bed": (24.0, "very quiet room at night in winter, soft wind outside the window, a clock ticking softly, "
                        "calm continuous ambience"),
    "fire_bed": (24.0, "cosy room with a crackling fireplace, soft wind outside, calm continuous ambience"),
}
MUSIC = {
    "theme": (80, "gentle wintery storybook children's music, celesta, soft strings, harp and glockenspiel, warm and "
                  "a little wistful, instrumental, slow tempo"),
    "magic": (140, "cheerful twinkling magical children's music, pizzicato strings, celesta, clarinet and sleigh "
                   "bells, wonder and joy, storybook, instrumental, medium tempo"),
    "night": (100, "sneaky tiptoe midnight children's music, pizzicato strings, bassoon, music box and soft "
                   "xylophone, curious and playful, storybook cartoon, instrumental, medium tempo"),
    "gift": (140, "warm heartwarming Christmas children's music, celesta, sleigh bells, soft strings and "
                  "glockenspiel, joyful and gentle storybook ending, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "magic": 9, "night": 25, "gift": 36}

POST = {
    "title": "The Elves and the Shoemaker 🧝👞 | Christmas Bedtime Story for Kids | Say Thank You",
    "hook": ("Mr. Hobb is a kind old shoemaker with only three coins and one last piece of leather. ❄️ He cuts "
             "it out at night... and in the morning a perfect pair of shoes is waiting on his workbench! Who is "
             "making the magic shoes? 👞✨ One snowy night before Christmas, Mr. and Mrs. Hobb hide behind the "
             "curtain and discover two tiny elves in thin, torn clothes. So they make the elves a very special "
             "gift... 🧝🎁\n"
             "A long, cosy 3D animated Christmas story with read-along English subtitles."),
    "lesson": "when someone helps you, say thank you.",
    "ages": "4–8",
    "based_on": ('Based on the Brothers Grimm fairy tale "The Elves and the Shoemaker" (public domain), retold '
                 "with original characters."),
    "chapters": {1: "A kind old shoemaker", 9: "The magic shoes", 25: "The midnight secret",
                 36: "A Christmas gift", 42: "Thank you!"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที รับคริสต์มาส มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ "
           "เหมาะให้ลูกฟังก่อนนอนและฝึกภาษา เรื่องเอลฟ์กับช่างทำรองเท้า ข้อคิด: เมื่อมีคนช่วยเรา อย่าลืมขอบคุณ"),
    "hashtags": ["theelvesandtheshoemaker", "christmasstory", "bedtimestory", "kidsstory", "fairytale", "readalong"],
    "tags": ["the elves and the shoemaker", "elves and the shoemaker story", "christmas story for kids",
             "christmas bedtime story", "brothers grimm", "bedtime stories for kids", "fairy tales for kids",
             "stories with moral", "read along story", "english stories for kids", "kids animation",
             "นิทานภาษาอังกฤษ", "นิทานคริสต์มาส"],
    "thumb": "Tip and Tap in their new red and green hats on the workbench (scene 46), big text \"THANK YOU!\"",
    "video": "the_elves_and_the_shoemaker_tela.mp4",
}
