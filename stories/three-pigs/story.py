"""Kids Tales — The Three Little Pigs, LONG version (~7 min, 54 parts). English folk tale (Joseph Jacobs, 1890, public
domain) with its turnip / apple / rolling-barrel tricks; original characters. Storyboard: storyboard.md.
Nobody gets eaten: the goofy wolf runs out of puff, lands in cold water, says sorry, and the pigs build him a house.
The 2-minute version is kept as story_2min.py.bak (+ audio/lines_2min).
tela lessons built in: the three look-alike pigs have size cues and stand in a row when together; no unreferenced
character is ever mentioned in a shot; small actions start already in place."""

SHORT = "tp"
TITLE = "The Three Little Pigs"
SUBTITLE = "an English folk tale"
MORAL = "Remember: hard work pays off!"
OUT_NAME = "the_three_little_pigs"

VOICES = {
    "PIP": ("en-US-AndrewNeural", "-8%", "+0Hz", "rubberband=pitch=1.35:formant=shifted"),    # lazy, cheerful
    "POP": ("en-US-AnaNeural", "-6%", "+0Hz", "anull"),                                      # bouncy
    "PENNY": ("en-GB-MaisieNeural", "-12%", "+0Hz", "anull"),                                # sensible, warm
    "WALLY": ("en-US-GuyNeural", "-12%", "+0Hz", "rubberband=pitch=0.94:formant=preserved"),  # blustery, silly
}
COLOR = {"N": "&H0000D7FF", "PIP": "&H0060A0D0", "POP": "&H005050FF", "PENNY": "&H00B469FF", "WALLY": "&H00F0B070"}

HUFF = "Then I'll huff, and I'll puff, and I'll blow your house in!"
LINES = [
    # act 1: setting off and building
    (1, "N", "Once upon a time, three little pigs set off to build houses of their own."),
    (2, "PENNY", "Let's each build a house. A good, strong one!"),
    (3, "N", "Pip found a big pile of straw. Straw is light, and straw is quick!"),
    (4, "PIP", "Ta-da! My straw house is done!"),
    (5, "PIP", "Now I can nap all day long!"),
    (6, "N", "Pop found lots of sticks. Sticks are quick too!"),
    (7, "POP", "Wonky is fine! Time to dance!"),
    (9, "N", "But Penny chose bricks. Bricks are heavy, and bricks are slow."),
    (10, "PENNY", "Brick by brick. It's hard work, but it's strong!"),
    (11, "POP", "Penny! Come and play with us!"),
    (12, "PENNY", "Not yet. I'm still building!"),
    (13, "N", "Penny worked and worked, until the sun went down."),
    # act 2: the wolf and the straw house
    (14, "N", "The next morning, a goofy grey wolf called Wally came over the hill."),
    (15, "WALLY", "Ooh, a little straw house! Time for a trick!"),
    (16, "WALLY", "Little pig, little pig, let me come in!"),
    (17, "PIP", "Not by the hair on my chinny-chin-chin!"),
    (18, "WALLY", HUFF),
    (19, "N", "So he huffed, and he puffed, and he blew the straw house down!"),
    (20, "PIP", "Pop! Help! The wolf blew my house away!"),
    # act 3: the stick house
    (21, "WALLY", "Little pigs, little pigs, let me come in!"),
    (22, "POP", "Not by the hair on our chinny-chin-chins!"),
    (23, "WALLY", HUFF),
    (24, "N", "Whoosh! Down came the stick house, and the two little pigs ran and ran!"),
    (25, "PENNY", "Quick, come inside!"),
    # act 4: the brick house
    (26, "WALLY", "Little pigs, little pigs, let me come in!"),
    (27, "PENNY", "Not by the hair on our chinny-chin-chins!"),
    (28, "WALLY", HUFF),
    (29, "N", "He huffed, and he puffed, and he puffed... but not one brick moved!"),
    (30, "WALLY", "Phew... I'm all out of puff!"),
    (31, "POP", "Hooray! Penny's house is super strong!"),
    # act 5: Wally's tricks
    (32, "WALLY", "Penny! I know a field of yummy turnips. Let's go together at six o'clock!"),
    (33, "PENNY", "Six o'clock? Okay, Wally!"),
    (34, "N", "But clever Penny got up at five, and picked the turnips all by herself."),
    (35, "WALLY", "Huh? Where did all the turnips go?"),
    (36, "WALLY", "Penny! There's an apple tree on the hill. Let's go at five o'clock!"),
    (37, "N", "Penny went at four o'clock. But this time, Wally came early too!"),
    (38, "WALLY", "Aha! Good morning, Penny!"),
    (39, "PENNY", "Here, Wally! Catch!"),
    (40, "N", "Wally chased that apple all the way down the hill, and Penny ran home."),
    (41, "N", "One day, Penny was rolling home a big barrel, when she saw Wally coming!"),
    (42, "PENNY", "Wheeeee!"),
    (43, "WALLY", "Aaah! A rolling monster! Run!"),
    (44, "PIP", "A rolling monster? Ha ha ha!"),
    # act 6: the chimney
    (45, "WALLY", "I'll sneak down the chimney!"),
    (46, "PENNY", "Footsteps on the roof! Quick, the cold water!"),
    (47, "WALLY", "Brrr! Too cold! Too cold!"),
    (48, "N", "Wally was cold, and wet, and very, very sorry."),
    # act 7: a house for Wally
    (49, "PENNY", "Here, Wally. Why do you want to come in so much?"),
    (50, "WALLY", "My cave is cold and damp. I never had a real house."),
    (51, "PIP", "Then let's build you one!"),
    (51, "POP", "With bricks!"),
    (52, "N", "So they all worked together, brick by brick, day after day."),
    (53, "WALLY", "My very own strong house! Thank you, friends!"),
    (54, "N", "And they all lived happily ever after. Remember: hard work pays off!"),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


PIG = "a little round pink cartoon pig with a curly tail, big friendly eyes and rosy cheeks"
BOARDS = {
    "pip": f"Pip, {PIG}, wearing a floppy straw sun hat and blue denim overalls, sleepy happy smile, standing upright.",
    "pop": f"Pop, {PIG}, wearing a red baseball cap backwards and a yellow t-shirt, dancing pose, standing upright.",
    "penny": (f"Penny, {PIG}, wearing a yellow builder's hard hat and a brown tool belt with a little trowel, "
              "clever confident smile, standing upright."),
    "wally": ("Wally the wolf, a tall lanky goofy cartoon wolf with scruffy grey fur, a big black nose, silly crooked "
              "grin, floppy ears and patched brown trousers, more funny than scary, standing upright."),
}
BOARD_SEEDS = [11, 23, 37]
# picked 2026-12-08: pip=1 pop=3 penny=2 wally=2 (boards/cast.jpg). Size cues match those boards so tela can tell the
# three pigs apart: Pip smallest and roundest, Pop middle with big ears, Penny tallest and fuzzy.
DESC = {
    "pip": ("Pip, the smallest and roundest of the three pigs, a little pink cartoon pig wearing a floppy straw sun "
            "hat and blue denim overalls"),
    "pop": ("Pop, a middle-sized pink cartoon pig with big pink ears, wearing a red cap backwards and a yellow "
            "t-shirt"),
    "penny": ("Penny, the tallest of the three pigs, a sturdy fuzzy pink cartoon pig wearing a yellow builder's hard "
              "hat and a brown tool belt with a trowel, no shirt"),
    "wally": "Wally, a tall lanky goofy grey cartoon wolf with a big black nose, floppy ears and patched brown trousers",
}
LOC = {
    "hill": "a sunny green countryside hill with a winding path, wildflowers and a big blue sky",
    "cross": "a fork on the sunny green hill where the dirt path splits into three paths",
    "field": "a golden field with a big haystack under a sunny blue sky",
    "straw": "a wobbly little house made of yellow straw on the sunny hillside",
    "woods": "the sunny edge of a little wood, with lots of fallen sticks on the grass",
    "sticks": "a wonky little house made of brown sticks on the sunny hillside",
    "brick": "a strong red brick cottage with a chimney, a green door and flower boxes, on the sunny hill",
    "inside": "the cosy living room of the red brick cottage, with a big stone fireplace, a wooden table and warm light",
    "turnips": "a misty turnip field at sunrise, with rows of green leafy turnips",
    "apple": "a big apple tree full of shiny red apples on a grassy hill in the soft early morning light",
    "roof": "the red tiled roof of the brick cottage, with its chimney, under a sunny sky",
    "wallyhouse": "a small new red brick house with a round window and a blue door, on the sunny hill",
}
SHOT = "[Shot 1 | 0.0-8.0s] "

PARTS = {
    # ---------------- act 1: setting off and building ----------------
    1: {"who": ["pip", "pop", "penny"], "summary": f"On {LOC['hill']}, three little pigs set off to build houses.",
        "shot": (SHOT + "Wide shot. The three little pigs walk happily in a single-file line along the winding path: "
                 "little Pip in his straw hat in front, Pop in his red cap in the middle and tall Penny in her yellow "
                 "hard hat and tool belt at the back, each carrying a small bundle on a stick over the shoulder."),
        "sound": "countryside birds, gentle breeze, happy little footsteps"},
    2: {"who": ["penny"], "summary": f"At {LOC['cross']}, Penny has a plan.",
        "shot": (SHOT + "Medium shot. Penny stands where the path splits into three, points down the three paths one by one, "
                 "then claps her hands. [{c1}] She says: " + q(2)),
        "sound": "hill ambience", "cues": ["p02_1_penny.wav"], "lead": 2.0},
    3: {"who": ["pip"], "summary": f"Pip finds {LOC['field']}.",
        "shot": (SHOT + "Medium shot. Pip skips into the golden field, sees the big haystack, gasps happily and hugs "
                 "an armful of straw."),
        "sound": "warm summer field, buzzing bees, rustling straw"},
    4: {"who": ["pip"], "summary": f"Pip builds {LOC['straw']} in a flash.",
        "shot": (SHOT + "Medium shot. [0.0-3.5s] Pip piles up straw super fast into a little round house. [{c1}] He "
                 "throws his arms in the air and says: " + q(4)),
        "sound": "hill ambience", "cues": ["p04_1_pip.wav"], "lead": 3.8},
    5: {"who": ["pip"], "summary": f"Pip relaxes next to {LOC['straw']}.",
        "shot": (SHOT + "Medium shot. Pip is already lying in a hammock next to his straw house. He gives a big "
                 "stretch and a yawn. [{c1}] He says: " + q(5) + " and closes his eyes with a smile."),
        "sound": "hill ambience", "cues": ["p05_1_pip.wav"], "lead": 2.0},
    6: {"who": ["pop"], "summary": f"Pop gathers sticks at {LOC['woods']}.",
        "shot": (SHOT + "Medium shot. Pop hops along the edge of the wood, picking up sticks one after another until "
                 "he carries a big wobbly armful, grinning."),
        "sound": "woodland birds, crunchy twigs, light footsteps"},
    7: {"who": ["pop"], "summary": f"Pop builds {LOC['sticks']}.",
        "shot": (SHOT + "Medium shot. [0.0-3.5s] Pop ties sticks together quickly into a wonky house; the little door "
                 "hangs crooked. [{c1}] He shrugs, grins and says: " + q(7)),
        "sound": "hill ambience", "cues": ["p07_1_pop.wav"], "lead": 3.8},
    8: {"who": ["pop"], "summary": f"Pop dances in front of {LOC['sticks']}.",
        "shot": (SHOT + "Medium-wide shot. Pop dances happily in front of his wonky stick house: he spins, hops, "
                 "wiggles his curly tail and kicks up his heels."),
        "sound": "happy hops and claps on the grass, birds, gentle breeze"},
    9: {"who": ["penny"], "summary": f"Penny pushes a wheelbarrow of bricks up {LOC['hill']}.",
        "shot": (SHOT + "Wide side view. Only one pig in the whole scene: Penny walks alone from left to right along the "
                 "path, pushing a small wheelbarrow full of red bricks in front of her, puffing, step by step."),
        "sound": "squeaky wheelbarrow wheel, heavy steps on the path, birds"},
    10: {"who": ["penny"], "summary": f"Penny carefully builds the walls of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Penny lays red bricks one by one with her trowel, wipes her brow and smiles. "
                  "[{c1}] She says: " + q(10)),
         "sound": "hill ambience", "cues": ["p10_1_penny.wav"], "lead": 1.6},
    11: {"who": ["pip", "pop"], "summary": "Pip and Pop come to play by a half-built brick wall on the sunny hill.",
         "shot": (SHOT + "Medium two-shot. Pip and Pop stand side by side and lean on a half-built brick wall, "
                  "waving to someone just outside the frame. [{c1}] Pop calls: " + q(11)),
         "sound": "hill ambience", "cues": ["p11_1_pop.wav"], "lead": 1.0},
    12: {"who": ["penny"], "summary": f"Penny keeps working on {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Penny keeps spreading mortar and placing bricks. She looks up, shakes her "
                  "head kindly and smiles. [{c1}] She says: " + q(12) + " and goes back to work."),
         "sound": "hill ambience", "cues": ["p12_1_penny.wav"], "lead": 1.8},
    13: {"who": ["penny"], "summary": f"At sunset Penny finishes {LOC['brick']}.",
         "shot": (SHOT + "Wide shot at golden sunset. Penny places the very last brick on top of the chimney of her "
                  "finished cottage, then stretches her arms up, tired but proud."),
         "sound": "evening birds, crickets starting, a soft breeze"},
    # ---------------- act 2: the wolf and the straw house ----------------
    14: {"who": ["wally"], "summary": f"Wally the wolf comes over {LOC['hill']} in the morning.",
         "shot": (SHOT + "Wide shot, morning. Wally strolls over the top of the hill with long goofy steps, swinging "
                  "his arms, then stops and shades his eyes to look around."),
         "sound": "morning birds, breeze over the grass, goofy footsteps"},
    15: {"who": ["wally"], "summary": f"Wally spots {LOC['straw']}.",
         "shot": (SHOT + "Medium shot. Wally peeks out from behind a bush, sees something, and rubs his hands together "
                  "with a silly sneaky grin. [{c1}] He whispers: " + q(15)),
         "sound": "hill ambience", "cues": ["p15_1_wally.wav"], "lead": 2.0},
    16: {"who": ["wally"], "summary": f"Wally knocks on the door of {LOC['straw']}.",
         "shot": (SHOT + "Medium shot. Wally tiptoes up to the straw house and knocks on the straw door. [{c1}] He "
                  "calls in a sing-song voice: " + q(16)),
         "sound": "hill ambience", "cues": ["p16_1_wally.wav"], "lead": 2.0},
    17: {"who": ["pip", "wally"], "summary": f"Pip refuses to open the door of {LOC['straw']}.",
         "shot": (SHOT + "Medium two-shot. Pip pokes his head out of a straw window, arms folded, while Wally waits "
                  "outside. [{c1}] Pip says: " + q(17)),
         "sound": "hill ambience", "cues": ["p17_1_pip.wav"], "lead": 1.0},
    18: {"who": ["wally"], "summary": f"Wally gets ready to blow at {LOC['straw']}.",
         "shot": (SHOT + "Medium close-up. Wally rolls up his sleeves and wiggles his fingers with a goofy grin. "
                  "[{c1}] He says: " + q(18)),
         "sound": "hill ambience", "cues": ["p18_1_wally.wav"], "lead": 0.8},
    19: {"who": ["wally", "pip"], "summary": f"Wally huffs and puffs and blows down {LOC['straw']}.",
         "shot": (SHOT + "Wide shot. Wally takes a giant breath, cheeks puffing up like balloons, and blows. The straw "
                  "house flies apart in a swirl of straw. Pip runs away down the path."),
         "sound": "a huge comic blowing whoosh, straw flying, little squeals"},
    20: {"who": ["pip", "pop"], "summary": f"Pip runs to {LOC['sticks']}.",
         "shot": (SHOT + "Medium two-shot. Pop opens the crooked door of his stick house; Pip, out of breath and "
                  "covered in bits of straw, grabs his arm. [{c1}] Pip says: " + q(20)),
         "sound": "hill ambience", "cues": ["p20_1_pip.wav"], "lead": 1.4},
    # ---------------- act 3: the stick house ----------------
    21: {"who": ["wally"], "summary": f"Wally knocks on the door of {LOC['sticks']}.",
         "shot": (SHOT + "Medium shot. Wally tiptoes up to the stick house and knocks on the crooked door. [{c1}] He "
                  "calls in a sing-song voice: " + q(21)),
         "sound": "hill ambience", "cues": ["p21_1_wally.wav"], "lead": 2.0},
    22: {"who": ["pip", "pop"], "summary": f"Pip and Pop refuse to open {LOC['sticks']}.",
         "shot": (SHOT + "Medium two-shot. Pip and Pop poke their heads out of the stick window side by side, arms "
                  "folded. [{c1}] Pop says: " + q(22)),
         "sound": "hill ambience", "cues": ["p22_1_pop.wav"], "lead": 1.0},
    23: {"who": ["wally"], "summary": f"Wally gets ready to blow at {LOC['sticks']}.",
         "shot": (SHOT + "Medium close-up. Wally cracks his knuckles, wiggles his eyebrows and grins. [{c1}] "
                  "He says: " + q(23)),
         "sound": "hill ambience", "cues": ["p23_1_wally.wav"], "lead": 0.8},
    24: {"who": ["wally", "pip", "pop"], "summary": f"Wally blows down {LOC['sticks']}; Pip and Pop run away.",
         "shot": (SHOT + "Wide shot. Wally blows hard and the stick house scatters like falling leaves. Pip and Pop "
                  "run away together down the hill."),
         "sound": "a big comic whoosh, sticks clattering, running feet"},
    25: {"who": ["penny", "pip", "pop"], "summary": f"At {LOC['brick']}, Penny lets her brothers in.",
         "shot": (SHOT + "Medium shot from outside, at the green door. Penny stands inside the doorway holding the door open, "
                  "waving her brothers in. [{c1}] She says: " + q(25) + " Pip and Pop run up the path and dash past "
                  "her into the house; Penny steps back inside and shuts the door, and nobody is left outside."),
         "sound": "hill ambience", "cues": ["p25_1_penny.wav"], "lead": 1.2},
    # ---------------- act 4: the brick house ----------------
    26: {"who": ["wally"], "summary": f"Wally knocks on the green door of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Wally tiptoes up to the brick cottage and knocks on the green door. [{c1}] He "
                  "calls in a sing-song voice: " + q(26)),
         "sound": "hill ambience", "cues": ["p26_1_wally.wav"], "lead": 2.0},
    27: {"who": ["penny"], "summary": f"Penny answers from the window of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Penny opens the window of the brick cottage, leans her elbows on the flower "
                  "box and folds her arms, calm and confident. [{c1}] She says: " + q(27)),
         "sound": "hill ambience", "cues": ["p27_1_penny.wav"], "lead": 1.4},
    28: {"who": ["wally"], "summary": f"Wally gets ready to blow at {LOC['brick']}.",
         "shot": (SHOT + "Medium close-up. Wally stretches his arms, jogs on the spot like an athlete and takes a "
                  "deep breath. [{c1}] He says: " + q(28)),
         "sound": "hill ambience", "cues": ["p28_1_wally.wav"], "lead": 1.0},
    29: {"who": ["wally"], "summary": f"Wally blows and blows at {LOC['brick']}.",
         "shot": (SHOT + "Wide shot. Wally blows and blows at the brick cottage until his face turns red and his "
                  "ears flap, but not one brick moves; only the flowers in the flower boxes wiggle."),
         "sound": "long comic blowing whoosh, flowers rustling, a wheeze"},
    30: {"who": ["wally"], "summary": f"Wally runs out of puff in front of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Wally wobbles, dizzy, and plops down on the grass. [{c1}] He wheezes: "
                  + q(30) + " and his tongue hangs out."),
         "sound": "hill ambience", "cues": ["p30_1_wally.wav"], "lead": 2.0},
    31: {"who": ["pip", "pop"], "summary": f"In {LOC['inside']}, Pip and Pop cheer.",
         "shot": (SHOT + "Medium two-shot inside. Pip and Pop hold hands and dance in a circle by the wooden table. "
                  "[{c1}] Pop says: " + q(31)),
         "sound": "inside ambience", "cues": ["p31_1_pop.wav"], "lead": 1.4},
    # ---------------- act 5: Wally's tricks ----------------
    32: {"who": ["wally"], "summary": f"Wally tries a sweet trick at the green door of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Wally stands at the green door with a big sweet smile, hands behind his back. "
                  "[{c1}] He says in a honey-sweet voice: " + q(32)),
         "sound": "hill ambience", "cues": ["p32_1_wally.wav"], "lead": 0.6},
    33: {"who": ["penny"], "summary": f"Penny answers from the window of {LOC['brick']}.",
         "shot": (SHOT + "Medium close-up. Penny leans out of the window and nods politely. [{c1}] She says: "
                  + q(33) + " Then she turns and gives a clever little wink."),
         "sound": "hill ambience", "cues": ["p33_1_penny.wav"], "lead": 1.0},
    34: {"who": ["penny"], "summary": f"Very early, Penny picks turnips in {LOC['turnips']}.",
         "shot": (SHOT + "Medium shot at dawn. Penny pulls big turnips out of the ground one by one and drops them "
                  "into her basket, humming, then hurries home with the full basket."),
         "sound": "quiet dawn, soft birdsong, turnips popping out of the soil"},
    35: {"who": ["wally"], "summary": f"Later, Wally arrives at {LOC['turnips']}, now all picked.",
         "shot": (SHOT + "Medium shot. Wally arrives yawning and stretching, then stops at a field full of empty "
                  "holes. He scratches his head. [{c1}] He says: " + q(35)),
         "sound": "dawn ambience", "cues": ["p35_1_wally.wav"], "lead": 2.6},
    36: {"who": ["wally"], "summary": f"Wally tries another trick at the green door of {LOC['brick']}.",
         "shot": (SHOT + "Medium shot. Wally knocks on the green door again, holding up a picture of a red apple "
                  "with a big sweet smile. [{c1}] He says: " + q(36)),
         "sound": "hill ambience", "cues": ["p36_1_wally.wav"], "lead": 0.8},
    37: {"who": ["penny"], "summary": f"Penny picks apples at {LOC['apple']}.",
         "shot": (SHOT + "Medium shot. Penny is already up in the apple tree, sitting on a branch and dropping shiny "
                  "red apples into her basket. Suddenly she freezes and looks down in surprise."),
         "sound": "early morning birds, leaves rustling, apples dropping into a basket"},
    38: {"who": ["wally", "penny"], "summary": f"Wally finds Penny at {LOC['apple']}.",
         "shot": (SHOT + "Medium two-shot. Wally stands at the foot of the apple tree, looking up and waving with a "
                  "big grin; Penny sits on a branch above him holding her basket. [{c1}] Wally says: " + q(38)),
         "sound": "dawn ambience", "cues": ["p38_1_wally.wav"], "lead": 1.2},
    39: {"who": ["penny", "wally"], "summary": f"Penny throws an apple far down {LOC['hill']}.",
         "shot": (SHOT + "Low-angle shot looking up into the apple tree. Penny sits on a high branch with her basket, far above "
                  "Wally, who stands down on the grass; she throws a big shiny apple far down the hill. "
                  "[{c1}] She says: " + q(39) + " Wally spins around and runs after the apple."),
         "sound": "dawn ambience", "cues": ["p39_1_penny.wav"], "lead": 0.8},
    40: {"who": ["wally"], "summary": f"Wally chases the rolling apple down {LOC['hill']}.",
         "shot": (SHOT + "Wide shot. Wally chases a rolling red apple down the steep grassy hill, trips over his own "
                  "feet and tumbles head over heels."),
         "sound": "tumbling, bumps on the grass, a silly yelp"},
    41: {"who": ["penny"], "summary": f"On the top of {LOC['hill']}, Penny rolls home a big wooden barrel.",
         "shot": (SHOT + "Medium shot. Penny rolls a big wooden barrel along the hilltop path. She stops, looks down "
                  "the hill, gasps, and quickly climbs inside the barrel."),
         "sound": "wooden barrel rolling on a path, breeze, birds"},
    42: {"who": ["penny"], "summary": f"Penny rolls down {LOC['hill']} inside the barrel.",
         "shot": (SHOT + "Wide shot. The big wooden barrel tips over and rolls fast down the steep grassy hill, "
                  "bouncing over bumps, with Penny's yellow hard hat peeking out of the open end. [{c1}] She shouts: "
                  + q(42)),
         "sound": "hill ambience", "cues": ["p42_1_penny.wav"], "lead": 3.0},
    43: {"who": ["wally"], "summary": f"Wally runs from a rolling barrel at the bottom of {LOC['hill']}.",
         "shot": (SHOT + "Medium shot. Wally looks up, his eyes pop wide open, his fur stands on end. [{c1}] He yells: "
                  + q(43) + " and runs away as fast as he can."),
         "sound": "hill ambience", "cues": ["p43_1_wally.wav"], "lead": 1.0},
    44: {"who": ["pip", "pop", "penny"], "summary": f"In {LOC['inside']}, the pigs laugh about the trick.",
         "shot": (SHOT + "Medium shot inside. The three pigs sit side by side on a bench at the wooden table: little "
                  "Pip, Pop and tall Penny. [{c1}] Pip says: " + q(44) + " and all three hold their tummies "
                  "laughing."),
         "sound": "inside ambience", "cues": ["p44_1_pip.wav"], "lead": 1.0},
    # ---------------- act 6: the chimney ----------------
    45: {"who": ["wally"], "summary": f"Wally climbs onto {LOC['roof']}.",
         "shot": (SHOT + "Medium shot. Wally is already on the roof, tiptoeing along the tiles to the chimney. He "
                  "peers down into it with a sneaky grin. [{c1}] He whispers: " + q(45)),
         "sound": "hill ambience", "cues": ["p45_1_wally.wav"], "lead": 3.0},
    46: {"who": ["penny"], "summary": f"In {LOC['inside']}, Penny hears footsteps on the roof.",
         "shot": (SHOT + "Medium shot inside. Penny looks up at the ceiling, ears twitching. [{c1}] She says: "
                  + q(46) + " She pushes a big wooden tub of cold water into the empty fireplace."),
         "sound": "inside ambience", "cues": ["p46_1_penny.wav"], "lead": 0.8},
    47: {"who": ["wally"], "summary": f"Wally lands in the tub of cold water in {LOC['inside']}.",
         "shot": (SHOT + "Medium shot of the fireplace. [0.0-1.0s] SPLASH! Wally drops down the chimney into the tub "
                  "of cold water. [{c1}] He jumps out, dripping and shivering, hugging himself, and yells: " + q(47)),
         "sound": "inside ambience", "cues": ["p47_1_wally.wav"], "lead": 2.0},
    48: {"who": ["wally"], "summary": f"In {LOC['inside']}, Wally sits by a warm fire, wet and sorry.",
         "shot": (SHOT + "Medium shot. Wally sits on the rug in front of a warm crackling fire, dripping wet, ears "
                  "drooping. He sneezes, then looks down, very sorry."),
         "sound": "crackling fire, water dripping, a small sneeze"},
    # ---------------- act 7: a house for Wally ----------------
    49: {"who": ["penny", "wally"], "summary": f"In {LOC['inside']}, Penny is kind to Wally.",
         "shot": (SHOT + "Medium two-shot. Penny wraps a blanket around Wally's shoulders and hands him a mug of hot "
                  "cocoa. [{c1}] She asks gently: " + q(49)),
         "sound": "inside ambience", "cues": ["p49_1_penny.wav"], "lead": 1.2},
    50: {"who": ["wally"], "summary": f"In {LOC['inside']}, Wally tells the truth.",
         "shot": (SHOT + "Medium close-up. Wally, wrapped in the blanket, holds the cocoa mug with both hands and "
                  "sniffles. [{c1}] He says sadly: " + q(50)),
         "sound": "inside ambience", "cues": ["p50_1_wally.wav"], "lead": 0.8},
    51: {"who": ["pip", "pop"], "summary": f"In {LOC['inside']}, Pip and Pop have an idea.",
         "shot": (SHOT + "Medium two-shot. Pip and Pop look at each other and grin. [{c1}] Pip says: " + q(51) +
                  " [{c2}] Pop punches the air and says: " + q(51, 1)),
         "sound": "inside ambience", "cues": ["p51_1_pip.wav", "p51_2_pop.wav"], "lead": 1.2},
    52: {"who": ["wally", "penny"], "summary": f"On {LOC['hill']}, Penny teaches Wally to build with bricks.",
         "shot": (SHOT + "Medium two-shot. Wally carries a stack of red bricks and Penny shows him how to spread the "
                  "mortar with her trowel; he lays a brick carefully and they both smile."),
         "sound": "trowel scraping, bricks clinking, birds, gentle breeze"},
    53: {"who": ["wally"], "summary": f"Wally moves into {LOC['wallyhouse']}.",
         "shot": (SHOT + "Medium shot. Wally leans out of the round window of his new little brick house, waving "
                  "happily. [{c1}] He says: " + q(53)),
         "sound": "hill ambience", "cues": ["p53_1_wally.wav"], "lead": 1.0},
    54: {"who": ["pip", "pop", "penny"], "summary": f"At sunset, in front of {LOC['brick']}, everyone is happy.",
         "shot": (SHOT + "Wide shot, slow pull-back at golden sunset. The three pigs stand side by side in a row in "
                  "front of the brick cottage, little Pip, Pop and tall Penny, planting flowers and laughing "
                  "together."),
         "sound": "evening birds, soft breeze, gentle happy laughter"},
}

NARR_AT = {1: 0.8, 3: 0.8, 6: 1.0, 9: 0.8, 13: 1.0, 14: 0.6, 19: 0.6, 24: 0.4, 29: 0.6, 34: 0.6, 37: 0.6,
           40: 0.6, 41: 0.4, 48: 1.0, 52: 0.8, 54: 0.8}
_OUT = "hill_bed"
_IN = "house_bed"
_DAWN = "dawn_bed"
BEDS = {n: (_IN if PARTS[n]["sound"] == "inside ambience" else _DAWN if PARTS[n]["sound"] == "dawn ambience" else _OUT)
        for n in PARTS if PARTS[n].get("cues")}
SPOT = {16: [("knock", 1.0)], 21: [("knock", 1.0)], 26: [("knock", 1.0)], 25: [("door", 5.6)],
        42: [("barrel", 0.3)], 43: [("barrel", 0.0)], 47: [("splash", 0.4)]}
SFX = {
    "hill_bed": (24.0, "field recording of a sunny countryside hill, songbirds, gentle breeze, calm continuous ambience"),
    "house_bed": (24.0, "quiet cosy cottage interior, soft crackling fireplace, calm continuous ambience"),
    "dawn_bed": (24.0, "quiet countryside at dawn, soft early birdsong, light breeze, calm continuous ambience"),
    "knock": (2.0, "three knocks on a light wooden door, close sound effect"),
    "splash": (2.0, "a big comic splash of someone falling into a tub of water, close sound effect"),
    "door": (2.0, "a wooden front door shutting with a firm thud, close sound effect"),
    "barrel": (4.0, "a big wooden barrel rolling and bumping fast down a grassy hill, rumbling, comic sound effect"),
}
MUSIC = {
    "theme": (125, "playful bouncy children's music, pizzicato strings, tuba, xylophone and clarinet, funny and "
                   "cheerful, storybook cartoon, instrumental, medium tempo"),
    "wolf": (155, "sneaky tiptoe children's cartoon music, pizzicato strings, bassoon and muted trumpet, mischievous "
                  "and funny, light percussion, storybook cartoon, instrumental, medium tempo"),
    "tricks": (140, "clever playful children's chase music, clarinet, xylophone and bouncy strings, cheeky and "
                    "funny, storybook cartoon, instrumental, lively tempo"),
    "finale": (72, "warm gentle happy children's music, soft strings, glockenspiel and flute, heartwarming storybook "
                   "ending, instrumental, slow tempo"),
}
# which part each music piece starts at; assemble crossfades them in order (one ACE-Step piece is at most 240 s)
MUSIC_AT = {"theme": 1, "wolf": 14, "tricks": 32, "finale": 48}

POST = {
    "title": "The Three Little Pigs 🐷🐺 | Full Bedtime Story for Kids | Hard Work Pays Off",
    "hook": ("Pip, Pop and Penny set off to build their very own houses: one of straw, one of sticks and one of "
             "strong red bricks. 🏠 Then along comes Wally, a silly, hungry wolf who huffs and puffs... and tries "
             "every trick he knows! Turnips at dawn, apples in a tree, a barrel rolling down the hill. 🍎🛢️ "
             "Can clever Penny keep everyone safe?\n"
             "This long, kind retelling has a happy ending for everyone, even the wolf! A 3D animated story "
             "with read-along English subtitles."),
    "lesson": "hard work pays off, and everyone deserves a second chance.",
    "ages": "3–8",
    "based_on": ('Based on the English folk tale "The Three Little Pigs" as told by Joseph Jacobs (1890, public '
                 "domain), retold with original characters. Nobody gets eaten in this version."),
    "chapters": {1: "Three little pigs build their houses", 14: "Wally the wolf and the straw house",
                 21: "The stick house", 26: "The strong brick house", 32: "Turnips, apples and a rolling barrel",
                 45: "Down the chimney!", 49: "A home for Wally"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องลูกหมูสามตัว ข้อคิด: ความขยันอดทนให้ผลเสมอ และทุกคนควรได้รับโอกาสครั้งที่สอง"),
    "hashtags": ["threelittlepigs", "bedtimestory", "kidsstory", "fairytale", "storiesforkids", "readalong"],
    "tags": ["the three little pigs", "three little pigs full story", "big bad wolf", "huff and puff",
             "bedtime stories for kids", "fairy tales for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ลูกหมูสามตัว"],
    "thumb": "Wally huffing and puffing at Penny's brick house (scenes 26–31), big text \"HUFF AND PUFF!\"",
    "video": "the_three_little_pigs_tela.mp4",
}
