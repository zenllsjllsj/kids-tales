"""Kids Tales — The Lion and the Mouse (Aesop, public domain; original characters). Storyboard: storyboard.md"""

SHORT = "lm"
TITLE = "The Lion and the Mouse"
SUBTITLE = "a fable by Aesop"
MORAL = "Remember: no act of kindness is too small!"
OUT_NAME = "the_lion_and_the_mouse"

VOICES = {
    "LEO": ("en-GB-RyanNeural", "-18%", "+0Hz", "rubberband=pitch=0.82:formant=preserved"),   # big, booming, friendly
    "MIMI": ("en-GB-MaisieNeural", "-6%", "+0Hz", "rubberband=pitch=1.22:formant=shifted"),   # tiny, quick, brave
}
COLOR = {"N": "&H0000D7FF", "LEO": "&H00309BFF", "MIMI": "&H00B469FF"}

LINES = [
    (1, "N", "Under a big shady tree, Leo the Lion was taking a nap."),
    (2, "N", "Along came Mimi, a tiny mouse, playing a running game."),
    (3, "LEO", "Who woke me up?!"),
    (4, "MIMI", "Please let me go! One day, I'll help you!"),
    (5, "LEO", "You? Help me? Ha ha! You're so tiny!"),
    (6, "MIMI", "Thank you, Leo!"),
    (7, "N", "A few days later, Leo went for a walk in the tall grass."),
    (8, "LEO", "Help! I'm stuck!"),
    (9, "N", "He pulled and pulled, but the net held tight."),
    (10, "MIMI", "Don't worry, Leo! I'm coming!"),
    (11, "N", "Nibble, nibble went Mimi's tiny teeth."),
    (12, "LEO", "You saved me, Mimi!"),
    (13, "MIMI", "I told you! Little friends can be big helpers!"),
    (14, "N", "From that day on, they were best friends. No act of kindness is too small!"),
]

BOARDS = {
    "leo": ("Leo the lion, a big round fluffy cartoon lion with golden fur, a huge soft orange mane, sleepy half-closed "
            "amber eyes and a gentle grin, standing on all fours."),
    "mimi": ("Mimi the mouse, a tiny cute grey cartoon mouse with big round pink ears, a long thin tail, bright shiny "
             "black eyes and a little blue bow on one ear, standing upright on her hind legs."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "leo": "Leo, a big round fluffy cartoon lion with golden fur, a huge soft orange mane and gentle amber eyes",
    "mimi": "Mimi, a tiny grey cartoon mouse with big round pink ears, a long tail and a little blue bow on one ear",
}
LOC = {
    "tree": ("a golden grassland with a big flat-topped acacia tree giving deep shade, warm afternoon sunlight, "
             "distant hills"),
    "grass": "tall golden grass swaying in the breeze on the sunny grassland",
    "sunset": "the grassland at golden sunset, orange sky, the acacia tree silhouetted",
}

PARTS = {
    1: {"who": ["leo"], "summary": f"In {LOC['tree']}, Leo the lion naps peacefully.",
        "shot": ("[Shot 1 | 0.0-8.0s] Wide establishing shot, slow push-in towards the tree. Leo sleeps on his side in "
                 "the shade, his big tummy rising and falling, the tip of his tail twitching. Birds hop nearby."),
        "sound": "warm savanna ambience, soft lion snoring, birds"},
    2: {"who": ["mimi", "leo"], "summary": f"In {LOC['tree']}, little Mimi plays and runs right over sleeping Leo.",
        "shot": ("[Shot 1 | 0.0-8.0s] Low ground-level shot. Mimi scampers through the grass chasing a butterfly, "
                 "giggling, then runs straight up Leo's paw and over his big nose without noticing he is there."),
        "sound": "savanna ambience, tiny pattering feet, soft snoring"},
    3: {"who": ["leo", "mimi"], "summary": f"In {LOC['tree']}, Leo wakes up and catches Mimi by the tail.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-1.2s] Leo's eyes snap open. He gently pins Mimi's tail under "
                 "one big paw and lifts his head. [{c1}] Leo frowns and says in a big voice: \"Who woke me up?!\" "
                 "Mimi freezes, eyes wide."),
        "sound": "savanna ambience", "cues": ["p03_1_leo.wav"], "lead": 1.4},
    4: {"who": ["mimi", "leo"], "summary": f"In {LOC['tree']}, tiny Mimi begs Leo to let her go.",
        "shot": ("[Shot 1 | 0.0-8.0s] Close-up of Mimi held gently under Leo's paw, Leo's big face looking down. "
                 "[{c1}] Mimi puts her tiny paws together and says bravely: \"Please let me go! One day, I'll help "
                 "you!\""),
        "sound": "savanna ambience", "cues": ["p04_1_mimi.wav"], "lead": 0.8},
    5: {"who": ["leo", "mimi"], "summary": f"In {LOC['tree']}, Leo laughs at the idea of a mouse helping a lion.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [{c1}] Leo throws his head back and laughs loudly: \"You? Help "
                 "me? Ha ha! You're so tiny!\" His mane shakes. Mimi looks up at him, small but serious."),
        "sound": "savanna ambience", "cues": ["p05_1_leo.wav"], "lead": 0.6},
    6: {"who": ["mimi", "leo"], "summary": f"In {LOC['tree']}, Leo lets Mimi go and she thanks him.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-1.5s] Leo smiles and lifts his paw. [{c1}] Mimi bows "
                 "politely and says: \"Thank you, Leo!\" Then she dashes away through the grass, waving."),
        "sound": "savanna ambience", "cues": ["p06_1_mimi.wav"], "lead": 1.6},
    7: {"who": ["leo"], "summary": f"A few days later Leo strolls proudly through {LOC['grass']}.",
        "shot": ("[Shot 1 | 0.0-8.0s] Tracking side shot. Leo walks proudly through the tall golden grass, head high, "
                 "mane blowing in the breeze, humming happily."),
        "sound": "wind in tall grass, birds, soft footsteps"},
    8: {"who": ["leo"], "summary": f"In {LOC['grass']}, a big rope net hidden in the grass springs up and traps Leo.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-2.0s] Whoosh! A big brown rope net hidden in the grass "
                 "springs up and wraps around Leo. [{c1}] Tangled up, Leo wriggles and calls out: \"Help! I'm "
                 "stuck!\""),
        "sound": "savanna ambience", "cues": ["p08_1_leo.wav"], "lead": 2.4},
    9: {"who": ["leo", "mimi"], "summary": f"Leo struggles in the net in {LOC['grass']}, while far away Mimi hears him.",
        "shot": ("[Shot 1 | 0.0-4.5s] Leo pulls and wriggles inside the rope net but it holds tight. [Shot 2 | "
                 "4.5-8.0s] Far away in the grass, Mimi's big pink ears pop up as she listens."),
        "sound": "ropes creaking, rustling grass"},
    10: {"who": ["mimi"], "summary": f"Mimi races through {LOC['grass']} to help Leo.",
         "shot": ("[Shot 1 | 0.0-8.0s] Low fast tracking shot. Mimi runs as fast as her little legs can go through "
                  "the tall grass, jumping over a pebble. [{c1}] She calls out: \"Don't worry, Leo! I'm coming!\""),
         "sound": "grass ambience", "cues": ["p10_1_mimi.wav"], "lead": 2.0},
    11: {"who": ["mimi", "leo"], "summary": f"In {LOC['grass']}, Mimi nibbles through the ropes of the net.",
         "shot": ("[Shot 1 | 0.0-8.0s] Close-up. Mimi nibbles the thick ropes of the net with her tiny teeth, one "
                  "rope after another, snap, snap, snap, while Leo watches through the net in surprise."),
         "sound": "tiny nibbling, ropes snapping one by one"},
    12: {"who": ["leo", "mimi"], "summary": f"In {LOC['grass']}, the net falls apart and Leo is free.",
         "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-2.5s] The net falls apart and Leo stretches, free. "
                  "[{c1}] He looks down at Mimi, amazed, and says: \"You saved me, Mimi!\""),
         "sound": "grass ambience", "cues": ["p12_1_leo.wav"], "lead": 2.6},
    # 13: tela 768 drew a second Mimi when she "climbs onto" the paw (seeds 1013, 3333) -> she starts on it
    13: {"who": ["mimi", "leo"], "summary": f"In {LOC['grass']}, proud Mimi stands on Leo's paw.",
         "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. Only two characters in the whole scene: ONE lion (Leo) and ONE "
                  "mouse (Mimi), no other animals. The single lion lies in the grass with one big front paw "
                  "stretched out; from the very first frame the one little Mimi is already standing on top of that "
                  "paw with her hands on her hips. [{c1}] She smiles and says: \"I told you! Little friends can be big helpers!\" Leo laughs "
                  "warmly."),
         "sound": "grass ambience", "cues": ["p13_1_mimi.wav"], "lead": 0.8},
    14: {"who": ["leo", "mimi"], "summary": f"Happy ending in {LOC['sunset']}: best friends walking home.",
         # tela 768 drew Mimi twice (one riding in the mane + one walking) with seeds 1014, 2014 -> side by side
         "shot": ("[Shot 1 | 0.0-8.0s] Wide shot, slow pull-back. Only two characters in the whole scene: ONE lion "
                  "(Leo) and ONE single little mouse (Mimi), never two mice. Leo walks slowly across the grassland "
                  "at sunset and little Mimi trots right beside his front paws; the two best friends look at each "
                  "other and smile."),
         "sound": "evening birds, gentle breeze"},
}
NARR_AT = {1: 0.8, 2: 0.6, 7: 0.8, 9: 0.6, 11: 0.8, 14: 0.8}
BEDS = {3: "savanna_bed", 4: "savanna_bed", 5: "savanna_bed", 6: "savanna_bed", 8: "grass_bed", 10: "grass_bed",
        12: "grass_bed", 13: "grass_bed"}
SPOT = {8: [("net_whoosh", 0.2)]}
SFX = {
    "savanna_bed": (24.0, "field recording of a warm African savanna afternoon, birds chirping, insects buzzing softly, "
                          "gentle warm breeze, calm continuous ambience"),
    "grass_bed": (24.0, "wind blowing through tall dry grass, soft rustling, a few birds, calm continuous ambience"),
    "net_whoosh": (2.0, "a rope net suddenly springing up from the grass, fast whoosh and rope snap, sound effect"),
}
MUSIC = {"theme": (130, "warm gentle African-inspired children's music, kalimba, soft marimba, light hand drums, "
                        "flute, playful and heartwarming, storybook, instrumental")}

POST = {
    "title": "The Lion and the Mouse 🦁🐭 | Bedtime Story for Kids | No Kindness Is Too Small",
    "hook": ("Leo the lion is having a lovely nap under a big shady tree... until tiny Mimi the mouse runs right "
             "over his nose! 🦁💤 Leo lets her go, and he laughs when she promises to help him one day. But when "
             "Leo gets tangled in a net in the tall grass, who comes to the rescue? 🐭✨\n"
             "A gentle 3D animated fable with read-along English subtitles."),
    "lesson": "no act of kindness is too small, and little friends can be big helpers.",
    "ages": "3–8",
    "based_on": 'Based on Aesop\'s fable "The Lion and the Mouse" (public domain), retold with original characters.',
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอนและฝึกภาษา "
           "เรื่องราชสีห์กับหนู ข้อคิด: ความมีน้ำใจไม่ว่าเล็กแค่ไหนก็มีค่าเสมอ"),
    "hashtags": ["thelionandthemouse", "bedtimestory", "kidsstory", "aesopsfables", "storiesforkids", "readalong"],
    "tags": ["the lion and the mouse", "lion and mouse story", "aesop fables for kids", "kindness story for kids",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "fable for kids", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน"],
    "thumb": "Mimi nibbling the net around big Leo (scene 11), big text \"LITTLE FRIEND, BIG HELP!\"",
    "video": "the_lion_and_the_mouse_tela.mp4",
}
