"""Kids Tales — The Little Red Hen, LONG version (~6:50, 50 parts). Farmyard folk tale (public domain); original
characters. Storyboard: storyboard.md. Kind ending: the friends say sorry, Ruby shares, and next spring everyone helps.
The 2-minute version is kept as story_2min.py.bak (+ audio/lines_2min).
tela lessons built in: every "Not I!" is its own one-character shot with a funny excuse (the old version had 9 of 14
parts with 3-4 characters; this one has 5 of 50); nothing that is not in the shot's references is mentioned."""

SHORT = "rh"
TITLE = "The Little Red Hen"
SUBTITLE = "a farmyard folk tale"
MORAL = "Remember: everyone helps, and everyone shares!"
OUT_NAME = "the_little_red_hen"

VOICES = {
    "RUBY": ("en-GB-LibbyNeural", "-10%", "+0Hz", "anull"),                                   # busy, cheerful hen
    "CAT": ("en-US-BrianNeural", "-20%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),   # lazy drawl
    "DOG": ("en-US-EricNeural", "-12%", "+0Hz", "rubberband=pitch=1.18:formant=preserved"),    # yawny puppy
    "DUCK": ("en-US-AnaNeural", "-6%", "+0Hz", "rubberband=pitch=1.15:formant=shifted"),        # sing-song duck
}
COLOR = {"N": "&H0000D7FF", "RUBY": "&H005050FF", "CAT": "&H00309BFF", "DOG": "&H0060A0D0", "DUCK": "&H00F0B070"}

MYSELF = "Then I'll do it myself!"
LINES = [
    # act 1: the farm and the grains
    (1, "N", "On a sunny little farm lived Ruby, the Little Red Hen."),
    (2, "N", "Cosmo the cat loved to sleep."),
    (3, "N", "Dudley the dog loved to play."),
    (4, "N", "And Daisy the duck loved her little mirror."),
    (5, "N", "One morning, Ruby found some shiny grains of wheat."),
    # planting
    (6, "RUBY", "Who will help me plant the wheat?"),
    (7, "CAT", "Not I! I'm too sleepy."),
    (8, "DOG", "Not I! I'm chasing my tail!"),
    (9, "DUCK", "Not I! I'm fixing my pretty bow."),
    (10, "RUBY", MYSELF),
    (11, "N", "So Ruby planted every grain, one by one, all by herself."),
    # watering
    (12, "RUBY", "Who will help me water the wheat?"),
    (13, "CAT", "Not I! Water is much too wet."),
    (14, "DOG", "Not I! I'm digging for a bone!"),
    (15, "DUCK", "Not I! I'm going for a swim!"),
    (16, "RUBY", MYSELF),
    (17, "N", "The sun shone, the rain fell, and the wheat grew tall and golden."),
    # cutting
    (18, "RUBY", "Who will help me cut the wheat?"),
    (19, "CAT", "Not I! I'm counting the clouds."),
    (20, "DOG", "Not I! I'm busy barking at butterflies!"),
    (21, "DUCK", "Not I! I just fluffed my feathers."),
    (22, "RUBY", MYSELF),
    (23, "N", "Snip, snip, snip! Ruby tied all the wheat into bundles."),
    # the mill
    (24, "RUBY", "Who will help me take the wheat to the mill?"),
    (25, "CAT", "Not I! It's much too far."),
    (26, "DOG", "Not I! My paws are tired."),
    (27, "DUCK", "Not I! The wind will mess up my bow!"),
    (28, "RUBY", MYSELF),
    (29, "N", "Ruby pushed the heavy wheat all the way up the bumpy lane."),
    (30, "N", "The big sails went round and round, and the wheat became soft white flour."),
    # baking
    (31, "RUBY", "Who will help me bake the bread?"),
    (32, "CAT", "Not I! I'll get flour on my fur."),
    (33, "DOG", "Not I! The oven is too hot!"),
    (34, "DUCK", "Not I! It's time for my beauty nap."),
    (35, "RUBY", MYSELF),
    (36, "N", "Ruby mixed and kneaded, and popped the bread into the oven."),
    (37, "N", "Soon, a warm, yummy smell floated all across the farm."),
    (38, "N", "Sniff, sniff! Suddenly, everybody was wide awake."),
    # eating
    (39, "RUBY", "Who will help me eat the bread?"),
    (40, "CAT", "I will! I will!"),
    (41, "DOG", "Me! Me! I will!"),
    (42, "DUCK", "Oh, I will! I'd love some!"),
    (43, "RUBY", "I planted, I watered, I cut, and I baked. All by myself!"),
    (44, "DUCK", "We're sorry, Ruby. We should have helped you."),
    (45, "CAT", "Next time, we'll help. We promise!"),
    (46, "RUBY", "Then let's share!"),
    (47, "N", "So they all sat down together, and shared the warm, golden bread."),
    # next spring
    (48, "RUBY", "Who will help me plant the wheat this spring?"),
    (49, "CAT", "I will!"),
    (49, "DOG", "I will!"),
    (49, "DUCK", "I will!"),
    (50, "N", "And from then on, everyone helped, and everyone shared!"),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "ruby": ("Ruby the little red hen, a plump red-brown cartoon hen with a yellow beak, a small red comb, bright "
             "friendly eyes and a little blue apron dusted with flour, standing."),
    "cat": ("Cosmo the cat, a chubby orange tabby cartoon cat with sleepy half-closed green eyes and a lazy smile, "
            "standing upright."),
    "dog": ("Dudley the dog, a floppy-eared brown cartoon puppy dog with a red collar, droopy sleepy eyes and a big "
            "yawn, standing upright."),
    "duck": ("Daisy the duck, a fluffy white cartoon duck with an orange beak, a pink bow on her head and a little "
             "hand mirror, standing."),
}
BOARD_SEEDS = [11, 23, 37]
# picked 2026-12-08: ruby=1 cat=1 dog=3 duck=1 (boards/cast.jpg)
DESC = {
    "ruby": "Ruby, a plump red-brown cartoon hen with a red comb, a yellow beak and a little blue apron",
    "cat": "Cosmo, a chubby orange tabby cartoon cat with sleepy green eyes and a lazy smile",
    "dog": "Dudley, a small floppy-eared brown cartoon puppy dog with a red collar",
    "duck": "Daisy, a fluffy white cartoon duck with an orange beak and a big pink bow on her head",
}
LOC = {
    "farm": "a sunny little farmyard with a red barn, a wooden fence, hay bales and a big tree",
    "field": "a small wheat field next to the farm under a blue sky",
    "pond": "a little farm pond with lily pads and reeds, next to the farmyard",
    "mill": "a dirt lane leading to a white windmill with turning sails beside the farm",
    "inmill": "inside the old windmill, with big turning millstones and a sack filling with white flour",
    "kitchen": "a cosy farmhouse kitchen with a brick oven, a wooden table and an open window looking onto the farmyard",
}
SHOT = "[Shot 1 | 0.0-8.0s] "


def ask(n, task, prop):
    return {"who": ["ruby"], "summary": f"Ruby asks for help to {task}.",
            "shot": (SHOT + f"Medium shot. Ruby {prop}, looks around and calls out to her friends, who are out of "
                     "the frame. [{c1}] She asks: " + q(n)),
            "sound": "farm ambience", "cues": [f"p{n:02d}_1_ruby.wav"], "lead": 2.0}


def no(n, who, where, doing, lead=1.6):
    return {"who": [who], "summary": f"In {where}, {DESC[who].split(',')[0]} says no.",
            "shot": (SHOT + f"Medium close-up. {doing} [{{c1}}] Without getting up, {('he' if who != 'duck' else 'she')}"
                     " says: " + q(n)).replace("[{{c1}}]", "[{c1}]"),
            "sound": "farm ambience", "cues": [f"p{n:02d}_1_{who}.wav"], "lead": lead}


def myself(n, work):
    return {"who": ["ruby"], "summary": f"Ruby does the work herself in {LOC['field']}.",
            "shot": (SHOT + "Medium shot. Ruby puts her wings on her hips and nods firmly. [{c1}] She says: " + q(n)
                     + f" Then {work}"),
            "sound": "farm ambience", "cues": [f"p{n:02d}_1_ruby.wav"], "lead": 0.8}


PARTS = {
    # ---------------- act 1: the farm ----------------
    1: {"who": ["ruby"], "summary": f"In {LOC['farm']}, Ruby the hen starts her day.",
        "shot": (SHOT + "Wide establishing shot, slow push-in. Ruby trots across the sunny farmyard with a happy "
                 "little hop, past the red barn and the hay bales."),
        "sound": "rooster crow far away, hens clucking, morning birds"},
    2: {"who": ["cat"], "summary": f"In {LOC['farm']}, Cosmo the cat sleeps on a hay bale.",
        "shot": (SHOT + "Medium shot. Cosmo the cat is curled up asleep on top of a hay bale in the sun; his tummy "
                 "goes up and down and his tail twitches."),
        "sound": "soft snoring, buzzing flies, farmyard birds"},
    3: {"who": ["dog"], "summary": f"In {LOC['farm']}, Dudley the puppy plays with a ball.",
        "shot": (SHOT + "Medium shot. Dudley the puppy bounces after a red ball across the grass, pounces on it and "
                 "rolls over happily."),
        "sound": "playful yips, a bouncing ball, farmyard birds"},
    4: {"who": ["duck"], "summary": f"In {LOC['farm']}, Daisy the duck admires herself in her mirror.",
        "shot": (SHOT + "Medium shot. Daisy the duck holds up her little hand mirror, straightens her pink bow and "
                 "smiles at herself, turning left and right."),
        "sound": "gentle quacking hum, farmyard birds, breeze"},
    5: {"who": ["ruby"], "summary": f"In {LOC['farm']}, Ruby finds grains of wheat.",
        "shot": (SHOT + "Medium shot. Ruby pecks around the farmyard, stops, and picks up a few shiny golden grains "
                 "of wheat in her wing, delighted."),
        "sound": "hen clucks, scratching in the dirt, birds"},
    # ---------------- planting ----------------
    6: ask(6, "plant the wheat", "holds up the shiny golden grains in her wing"),
    7: no(7, "cat", "the farmyard", "Cosmo lies on a sunny hay bale and opens just one sleepy eye."),
    8: no(8, "dog", "the farmyard", "Dudley stands right in front of the red wooden barn wall and spins round and round, chasing his own tail.", 2.0),
    9: no(9, "duck", "the farmyard", "Daisy looks into her little hand mirror and pats her pink bow."),
    10: myself(10, "she puts on a little straw sun hat and digs small holes in the soil with a tiny spade."),
    11: {"who": ["ruby"], "summary": f"In {LOC['field']}, Ruby plants the grains.",
         "shot": (SHOT + "Medium shot. Ruby walks along a neat row in the brown soil, dropping one grain into each "
                  "little hole and patting the soil down with her foot."),
         "sound": "soft patting of soil, birds, gentle breeze"},
    # ---------------- watering ----------------
    12: ask(12, "water the wheat", "holds a little green watering can next to rows of tiny green shoots"),
    13: no(13, "cat", "the farmyard", "Cosmo, lying on the fence, shudders and pulls his paws in away from a "
                                      "puddle."),
    14: no(14, "dog", "the farmyard", "Dudley digs a hole in the grass with his front paws, dirt flying "
                                      "everywhere."),
    15: no(15, "duck", LOC["pond"], "Daisy paddles happily on the little pond, with a lily pad on her head.", 1.2),
    16: myself(16, "in her little blue apron, she picks up her little green watering can and waters the little green shoots one by one, humming."),
    17: {"who": [], "summary": f"Time passes in {LOC['field']}.",
         "shot": (SHOT + "Time-lapse shot of the field: tiny green shoots grow taller and taller, sun and rain pass "
                  "over, and they turn into tall golden wheat swaying in the sun. No characters in the shot."),
         "sound": "gentle breeze through wheat, a short rain shower, birds"},
    # ---------------- cutting ----------------
    18: ask(18, "cut the wheat", "holds a little sickle in front of the tall golden wheat"),
    19: no(19, "cat", "the farmyard", "Cosmo lies on his back in the grass, pointing a lazy paw at the clouds."),
    20: no(20, "dog", "the farmyard", "Dudley jumps and snaps playfully at a fluttering yellow butterfly.", 2.0),
    21: no(21, "duck", "the farmyard", "Daisy fluffs up her white feathers into a big puffy ball and admires them "
                                       "in her mirror."),
    22: myself(22, "in her little blue apron, she starts cutting the golden wheat with her curved sickle, swish, swish."),
    23: {"who": ["ruby"], "summary": f"In {LOC['field']}, Ruby ties the wheat into bundles.",
         "shot": (SHOT + "Medium shot. Ruby ties the cut golden wheat into neat bundles with string and stacks them "
                  "on a little wooden wheelbarrow, wiping her brow."),
         "sound": "rustling wheat, string pulled tight, birds"},
    # ---------------- the mill ----------------
    24: ask(24, "take the wheat to the mill", "stands next to her wheelbarrow piled high with wheat bundles"),
    25: no(25, "cat", "the farmyard", "Cosmo stretches out long on top of the wooden fence and yawns."),
    26: no(26, "dog", "the farmyard", "Dudley flops onto his back with all four paws in the air."),
    27: no(27, "duck", "the farmyard", "A breeze blows past and Daisy holds the big pink bow on top of her head in place with one wing."),
    28: myself(28, "she grabs the handles of the wheelbarrow and starts to push."),
    29: {"who": ["ruby"], "summary": f"Ruby pushes the wheat along {LOC['mill']}.",
         "shot": (SHOT + "Wide shot. Ruby pushes the heavy wheelbarrow up the bumpy dirt lane towards the white "
                  "windmill, puffing but smiling, the big sails turning slowly."),
         "sound": "creaky wheelbarrow, windmill sails creaking, breeze"},
    30: {"who": ["ruby"], "summary": f"Ruby watches the wheat become flour {LOC['inmill']}.",
         "shot": (SHOT + "Medium shot inside the windmill. The big millstones turn round and round, white flour pours "
                  "into a sack, and Ruby claps her wings with joy, a little dusty with flour."),
         "sound": "rumbling millstones, creaking wood, flour pouring"},
    # ---------------- baking ----------------
    31: {**ask(31, "bake the bread", "stands at the kitchen door holding a sack of white flour"),
         "summary": f"At the door of {LOC['kitchen']}, Ruby asks for help to bake the bread."},
    32: no(32, "cat", "the farmyard", "Cosmo, curled up in a sunny window box, licks his orange fur clean."),
    33: no(33, "dog", "the farmyard", "Dudley lies in the cool shade of the big tree, panting with his tongue "
                                      "out."),
    34: no(34, "duck", "the farmyard", "Daisy puts on a little pink sleep mask and settles into a pile of straw."),
    35: {**myself(35, "she rolls up her sleeves and starts mixing flour and water in a big bowl."),
         "summary": f"In {LOC['kitchen']}, Ruby starts baking.", "sound": "kitchen ambience"},
    36: {"who": ["ruby"], "summary": f"In {LOC['kitchen']}, Ruby bakes the bread.",
         "shot": (SHOT + "Medium shot. Ruby kneads the dough on the wooden table, shapes a round loaf, and slides it "
                  "into the glowing brick oven with a wooden paddle."),
         "sound": "soft thumps of kneading, crackling oven fire"},
    37: {"who": [], "summary": f"A warm smell drifts out of {LOC['kitchen']} across {LOC['farm']}.",
         "shot": (SHOT + "Wide shot. Warm golden steam curls out of the open kitchen window and floats across the "
                  "sunny farmyard, past the red barn and the hay bales. No characters in the shot."),
         "sound": "gentle breeze, birds, a soft cosy hum of the oven"},
    38: {"who": ["cat", "dog", "duck"], "summary": f"Outside {LOC['kitchen']}, the friends smell the bread.",
         "shot": (SHOT + "Medium-wide shot. Cosmo, Dudley and Daisy stand side by side in a row outside the open "
                  "kitchen window, noses up in the air, sniffing, their eyes growing big and wide."),
         "sound": "sniffing, tummies rumbling, birds"},
    # ---------------- eating ----------------
    39: {"who": ["ruby"], "summary": f"In {LOC['kitchen']}, Ruby holds up the fresh bread.",
         "shot": (SHOT + "Medium shot. Ruby holds up a big round golden loaf, steam rising from it, and looks towards "
                  "the open window. [{c1}] She asks: " + q(39)),
         "sound": "kitchen ambience", "cues": ["p39_1_ruby.wav"], "lead": 1.4},
    40: {"who": ["cat"], "summary": f"At the window of {LOC['kitchen']}, Cosmo is suddenly wide awake.",
         "shot": (SHOT + "Medium close-up. Cosmo, a plain furry orange tabby cat with no clothes on, pops up at the window sill, wide awake, eyes sparkling, waving both "
                  "paws. [{c1}] He says: " + q(40)),
         "sound": "kitchen ambience", "cues": ["p40_1_cat.wav"], "lead": 1.2},
    41: {"who": ["dog"], "summary": f"At the window of {LOC['kitchen']}, Dudley bounces with joy.",
         "shot": (SHOT + "Medium close-up. Dudley bounces up and down at the window sill, ears flapping, tail "
                  "wagging fast. [{c1}] He says: " + q(41)),
         "sound": "kitchen ambience", "cues": ["p41_1_dog.wav"], "lead": 1.0},
    42: {"who": ["duck"], "summary": f"At the window of {LOC['kitchen']}, Daisy flaps her wings.",
         "shot": (SHOT + "Medium close-up. Daisy flaps her wings excitedly at the window sill, her pink bow "
                  "bouncing. [{c1}] She says: " + q(42)),
         "sound": "kitchen ambience", "cues": ["p42_1_duck.wav"], "lead": 1.0},
    43: {"who": ["ruby"], "summary": f"In {LOC['kitchen']}, Ruby reminds them who did the work.",
         "shot": (SHOT + "Medium close-up. Ruby holds the loaf close, raises one eyebrow and counts on her wing "
                  "feathers. [{c1}] She says: " + q(43)),
         "sound": "kitchen ambience", "cues": ["p43_1_ruby.wav"], "lead": 0.6},
    44: {"who": ["cat", "dog", "duck"], "summary": f"Outside {LOC['kitchen']}, the friends are sorry.",
         "shot": (SHOT + "Medium shot. Cosmo, Dudley and Daisy stand side by side in a row, looking down at their "
                  "feet, very sorry. [{c1}] Daisy says softly: " + q(44)),
         "sound": "farm ambience", "cues": ["p44_1_duck.wav"], "lead": 1.0},
    45: {"who": ["cat"], "summary": f"Outside {LOC['kitchen']}, Cosmo makes a promise.",
         "shot": (SHOT + "Medium close-up. Cosmo looks up, puts a paw on his heart and nods seriously. [{c1}] He "
                  "says: " + q(45)),
         "sound": "farm ambience", "cues": ["p45_1_cat.wav"], "lead": 1.0},
    46: {"who": ["ruby"], "summary": f"In {LOC['kitchen']}, Ruby forgives her friends.",
         "shot": (SHOT + "Medium shot. Ruby's face softens into a big warm smile. [{c1}] She says: " + q(46) +
                  " and breaks the golden loaf into pieces, steam puffing out."),
         "sound": "kitchen ambience", "cues": ["p46_1_ruby.wav"], "lead": 1.2},
    47: {"who": ["ruby", "cat", "dog", "duck"], "summary": f"In {LOC['kitchen']}, everyone shares the bread.",
         "shot": (SHOT + "Wide shot. Ruby, Cosmo, Dudley and Daisy sit around the little wooden table, one on each "
                  "side, each eating a piece of warm bread and laughing together."),
         "sound": "happy munching, giggles, crackling oven"},
    # ---------------- next spring ----------------
    48: {"who": ["ruby"], "summary": f"Next spring, in {LOC['farm']}, Ruby has new grains.",
         "shot": (SHOT + "Medium shot, spring flowers everywhere. Ruby holds up a little bag of new grains and calls "
                  "out with a smile. [{c1}] She asks: " + q(48)),
         "sound": "farm ambience", "cues": ["p48_1_ruby.wav"], "lead": 1.2},
    49: {"who": ["cat", "dog", "duck"], "summary": f"In {LOC['farm']}, the friends all want to help.",
         "shot": (SHOT + "Medium shot. Cosmo, Dudley and Daisy stand side by side in a row, each holding a little "
                  "garden tool. [{c1}] Cosmo raises his paw: " + q(49) + " [{c2}] Dudley jumps: " + q(49, 1) +
                  " [{c3}] Daisy waves her wing: " + q(49, 2)),
         "sound": "farm ambience", "cues": ["p49_1_cat.wav", "p49_2_dog.wav", "p49_3_duck.wav"], "lead": 1.0,
         "gap": 0.35},
    50: {"who": ["ruby", "cat", "dog", "duck"], "summary": f"In {LOC['field']}, everyone works together.",
         "shot": (SHOT + "Wide shot, slow pull-back. Ruby, Cosmo, Dudley and Daisy plant seeds together in a row in "
                  "the spring field, passing a watering can along and laughing."),
         "sound": "birds, gentle breeze, happy laughter"},
}

NARR_AT = {1: 0.8, 2: 1.2, 3: 1.2, 4: 1.0, 5: 0.8, 11: 0.8, 17: 0.8, 23: 0.8, 29: 0.8, 30: 0.6, 36: 0.8,
           37: 0.8, 38: 1.0, 47: 0.8, 50: 0.8}
BEDS = {n: ("kitchen_bed" if PARTS[n]["sound"] == "kitchen ambience" else "farm_bed")
        for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "farm_bed": (24.0, "field recording of a sunny farmyard, hens clucking softly, birds, a gentle breeze, calm "
                       "continuous ambience"),
    "kitchen_bed": (24.0, "quiet cosy farmhouse kitchen, soft crackling oven fire, birds faintly outside the window, "
                          "calm continuous ambience"),
}
MUSIC = {
    "theme": (140, "cheerful country farmyard children's music, banjo, fiddle, whistle and light percussion, playful "
                   "and warm, storybook, instrumental, medium tempo"),
    "work": (175, "busy bouncy country children's music, plucky banjo, ukulele, clapping and light percussion, "
                  "hard-working and cheerful, storybook, instrumental, medium tempo"),
    "bread": (65, "funny tiptoe children's music, pizzicato strings, bassoon and xylophone, curious and cheeky, "
                  "storybook cartoon, instrumental, medium tempo"),
    "finale": (70, "warm gentle happy children's music, soft fiddle, acoustic guitar and glockenspiel, heartwarming "
                   "storybook ending, instrumental, slow tempo"),
}
MUSIC_AT = {"theme": 1, "work": 17, "bread": 37, "finale": 44}

POST = {
    "title": "The Little Red Hen 🐔🍞 | Full Bedtime Story for Kids | Everyone Helps, Everyone Shares",
    "hook": ("Ruby the little red hen finds some shiny grains of wheat and asks her friends for help. \"Not I!\" "
             "says sleepy Cosmo the cat. \"Not I!\" says playful Dudley the dog. \"Not I!\" says Daisy the duck... "
             "again and again! 🐔🌾 So Ruby plants, waters, cuts, takes the wheat to the mill and bakes the "
             "bread all by herself. But when the warm bread comes out of the oven, guess who wants to help eat "
             "it? 🍞\n"
             "A long 3D animated folk tale with read-along English subtitles and a kind ending: next spring, "
             "everyone helps."),
    "lesson": "everyone helps, and everyone shares.",
    "ages": "3–8",
    "based_on": 'Based on the folk tale "The Little Red Hen" (public domain), retold with original characters.',
    "chapters": {1: "Life on the farm", 6: "Who will help me plant the wheat?", 12: "Watering the wheat",
                 18: "Cutting the wheat", 24: "Off to the mill", 31: "Baking the bread",
                 39: "Who will help me eat it?", 48: "Next spring"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องแม่ไก่สีแดง ข้อคิด: ช่วยกันทำ แล้วแบ่งปันกัน"),
    "hashtags": ["thelittleredhen", "bedtimestory", "kidsstory", "folktale", "storiesforkids", "readalong"],
    "tags": ["the little red hen", "little red hen story", "who will help me", "farm animals story",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "folk tale for kids", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "แม่ไก่สีแดง"],
    "thumb": "Ruby holding the warm golden loaf with the three friends' hungry faces (scene 39–44), big text \"NOT I!\"",
    "video": "the_little_red_hen_tela.mp4",
}
