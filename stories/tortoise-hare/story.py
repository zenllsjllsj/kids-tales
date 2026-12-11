"""Kids Tales ep. 2 — The Tortoise and the Hare (Aesop, public domain; original characters).
Storyboard: storyboard.md. Engine: kids-tales/engine (python <script>.py tortoise-hare ...)."""

SHORT = "th"                                   # file label prefix in ComfyUI outputs
TITLE = "The Tortoise and the Hare"
SUBTITLE = "a fable by Aesop"
MORAL = "Remember: slow and steady wins the race!"
OUT_NAME = "the_tortoise_and_the_hare"

# ---- voices: who -> (edge voice, rate, pitch, ffmpeg post-filter); narrator "N" comes from the engine
VOICES = {
    "ZIP": ("en-US-ChristopherNeural", "-8%", "+0Hz", "rubberband=pitch=1.38:formant=shifted"),   # bouncy show-off hare
    "TOBY": ("en-GB-RyanNeural", "-26%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),      # calm, warm tortoise
    "OLIVE": ("en-GB-LibbyNeural", "-12%", "+0Hz", "anull"),                                      # wise owl judge
}
COLOR = {"N": "&H0000D7FF", "ZIP": "&H00309BFF", "TOBY": "&H0032CD32", "OLIVE": "&H00F0B070"}   # ASS BGR

LINES = [
    (1, "N", "In a sunny meadow by the forest lived a very speedy hare named Zip."),
    (2, "ZIP", "I'm the fastest in the whole forest!"),
    (3, "ZIP", "Ha! You're so slow, Toby!"),
    (4, "TOBY", "Let's have a race, Zip."),
    (4, "ZIP", "A race? With you? Okay!"),
    (5, "OLIVE", "Ready... set... GO!"),
    (6, "N", "Zip zoomed away like the wind. Toby walked slowly... and steadily."),
    (7, "ZIP", "Toby is miles behind. I'll take a little nap!"),
    (8, "N", "So Zip lay down... and fell fast asleep."),
    (9, "TOBY", "Slow and steady. Step by step."),
    (10, "N", "Toby never stopped. Not even once."),
    (11, "ZIP", "Oh no! The race!"),
    (12, "OLIVE", "Toby wins!"),
    (13, "ZIP", "You won, Toby! I'm sorry I laughed."),
    (13, "TOBY", "That's okay. Let's be friends!"),
    (14, "N", "And Zip learned something very important. Slow and steady wins the race!"),
]

# ---- character boards (Qwen-Image 2.1 Turbo, engine adds the shared board style)
BOARDS = {
    "zip": ("Zip the hare, a tall slim cartoon hare with sandy-orange fur, a cream belly, very long upright ears with "
            "pink insides, big bright blue eyes and a cheeky confident grin, wearing red running shoes and a white "
            "sweatband on his forehead, standing upright on his hind legs."),
    "toby": ("Toby the tortoise, a small round friendly cartoon tortoise with smooth green skin, a domed brown shell "
             "with a golden-brown hexagon pattern, kind brown eyes and a gentle smile, wearing a green-and-yellow "
             "striped knitted scarf, standing upright on his back legs."),
    "olive": ("Olive the owl, a round fluffy grey-brown cartoon owl with a cream face, big round glasses, large amber "
              "eyes and a friendly smile, holding a little red flag in one wing, standing."),
}
BOARD_SEEDS = [11, 23, 37]

# ---- H3 subject text (must match the chosen boards)
DESC = {
    "zip": ("Zip, a tall slim cartoon hare with sandy-orange fur, very long ears, big bright blue eyes, red running "
            "shoes and a white sweatband on his forehead"),
    "toby": ("Toby, a small round cartoon tortoise with green skin, a brown hexagon-patterned shell, kind brown eyes "
             "and a green-and-yellow striped scarf"),
    "olive": "Olive, a round fluffy grey-brown cartoon owl with big round glasses, holding a little red flag",
}
LOC = {
    "meadow": ("a sunny green meadow at the edge of a leafy forest, colourful wildflowers, a dirt path winding towards "
               "a big oak tree, bright blue sky with fluffy clouds"),
    "start": ("the start of a dirt race path in the sunny meadow, a line scratched across the path, a tree stump "
              "beside it, little forest animals (squirrels, rabbits, birds, a hedgehog) watching from the grass"),
    "forest": "a winding dirt path through a sunny forest with tall trees, ferns and dappled golden sunlight",
    "tree": "a big shady tree with soft grass and clover beneath it, beside the sunny forest path",
    "finish": ("a small grassy hill in the sunny meadow; at the top a finish-line ribbon stretched between two trees, "
               "little forest animals cheering on both sides"),
    "sunset": "the meadow path at golden sunset, long soft shadows, warm orange sky",
}

# ---- parts (8 s). cues = [(start s, line wav)] -> 🎤 Force Audio; times set from the measured line lengths
PARTS = {
    1: {"who": ["zip"],
        "summary": f"Opening of the story in {LOC['meadow']}: Zip the hare stretches happily on a log.",
        "shot": ("[Shot 1 | 0.0-8.0s] Wide establishing shot, slow smooth camera push-in across the meadow. Butterflies "
                 "and birds flutter by. Zip stands on a fallen log, stretches his long legs, bounces on his toes and "
                 "grins, full of energy."),
        "sound": "birdsong, gentle breeze, buzzing bees"},
    2: {"who": ["zip"],
        "summary": f"In {LOC['meadow']}, Zip shows off how fast he can run.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium-wide shot. [0.0-4.0s] Zip zooms around the meadow in a big circle so fast "
                 "he leaves a little trail of dust and flying petals, then skids to a stop in front of the camera. "
                 "[4.6-6.7s] He strikes a proud pose, thumbs up, and says: \"I'm the fastest in the whole forest!\" "
                 "[6.7-8.0s] He winks."),
        "sound": "meadow ambience", "cues": [(4.6, "p02_1_zip.wav")]},
    3: {"who": ["toby", "zip"],
        "summary": f"On the path through {LOC['meadow']}, Zip teases slow Toby the tortoise.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium two-shot following the path. Toby walks slowly along the dirt path on the "
                 "left, smiling. [0.0-3.0s] Zip hops in circles around him. [3.4-6.7s] Zip points at Toby, holds his "
                 "tummy laughing and says: \"Ha! You're so slow, Toby!\" [6.7-8.0s] Toby just keeps smiling calmly."),
        "sound": "meadow ambience", "cues": [(3.4, "p03_1_zip.wav")]},
    4: {"who": ["toby", "zip"],
        "summary": f"On the path in {LOC['meadow']}, calm Toby challenges Zip to a race and Zip laughs and agrees.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium two-shot at ground level, Toby on the left facing Zip on the right. "
                 "[0.5-2.2s] Toby stops, looks up at Zip with a calm smile and says: \"Let's have a race, Zip.\" "
                 "[2.2-2.7s] Zip's long ears shoot straight up in surprise. [2.7-6.4s] Zip laughs and says: \"A race? "
                 "With you? Okay!\" [6.4-8.0s] Zip shakes Toby's hand with a big grin."),
        "sound": "meadow ambience", "cues": [(0.5, "p04_1_toby.wav"), (2.7, "p04_2_zip.wav")]},
    5: {"who": ["olive", "zip", "toby"],
        "summary": f"At {LOC['start']}, Olive the owl starts the race.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium-wide shot of the start line. Zip crouches like a sprinter on the line, "
                 "Toby stands beside him, and Olive stands on the tree stump holding up her little red flag. Forest "
                 "animals watch excitedly. [1.5-3.9s] Olive says: \"Ready... set... GO!\" [3.7s] She swishes the "
                 "flag down. [3.9-8.0s] Zip shoots off out of frame in a puff of dust while Toby takes his first slow step."),
        "sound": "meadow ambience", "cues": [(1.5, "p05_1_olive.wav")]},
    6: {"who": ["zip", "toby"],
        "summary": f"The race begins on {LOC['forest']}: Zip races far ahead while Toby walks slowly and steadily.",
        "shot": ("[Shot 1 | 0.0-4.0s] Low fast tracking shot: Zip races along the forest path like the wind, ears "
                 "flapping, leaves swirling behind him. [Shot 2 | 4.0-8.0s] Calm shot: Toby walks slowly and steadily "
                 "along the same path, one step at a time, with a determined little smile."),
        "sound": "a fast cartoon whoosh, rustling leaves, then calm forest birdsong"},
    7: {"who": ["zip"],
        "summary": f"Far along {LOC['forest']}, Zip looks back, can't see Toby, and decides to take a nap under {LOC['tree']}.",
        "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-2.8s] Zip skids to a stop next to a big shady tree, shades his "
                 "eyes with one paw and looks back down the empty path. [3.0-6.7s] He yawns, stretches and says: "
                 "\"Toby is miles behind. I'll take a little nap!\" [6.7-8.0s] He flops down onto the soft grass."),
        "sound": "forest ambience", "cues": [(3.0, "p07_1_zip.wav")]},
    8: {"who": ["zip"],
        "summary": f"Under {LOC['tree']}, Zip falls fast asleep.",
        "shot": ("[Shot 1 | 0.0-8.0s] Close shot. Zip sleeps peacefully on his back in the grass under the tree, paws "
                 "on his tummy, long ears flopped over his eyes, his tummy rising and falling. A little butterfly lands "
                 "on his nose and his nose twitches."),
        "sound": "soft gentle snoring, quiet forest birdsong"},
    9: {"who": ["toby", "zip"],
        "summary": f"On {LOC['forest']}, Toby quietly walks past Zip, who is still asleep under the tree.",
        "shot": ("[Shot 1 | 0.0-8.0s] Wide shot. Zip is fast asleep under the tree in the background. Toby walks past "
                 "him slowly in the foreground, looks at the sleeping hare, smiles, and keeps going. [2.5-6.2s] Toby "
                 "says softly: \"Slow and steady. Step by step.\""),
        "sound": "forest ambience", "cues": [(2.5, "p09_1_toby.wav")]},
    10: {"who": ["toby"],
         "summary": f"Toby keeps walking and climbs towards {LOC['finish']}.",
         "shot": ("[Shot 1 | 0.0-8.0s] Low angle shot. Toby climbs the little grassy hill one slow step at a time, "
                  "determined and smiling. At the top of the hill the finish ribbon waits between two trees and the "
                  "little forest animals jump and cheer for him."),
         "sound": "small animals cheering in the distance, birdsong"},
    11: {"who": ["zip"],
         "summary": f"Under {LOC['tree']}, Zip wakes up, sees how late it is, and sprints for the finish.",
         "shot": ("[Shot 1 | 0.0-8.0s] Medium shot. [0.0-1.0s] Zip wakes with a jump, his ears springing up. "
                  "[1.0-3.4s] He sees the sun is low and says in panic: \"Oh no! The race!\" [3.5-8.0s] He leaps up "
                  "and sprints away up the path as fast as he can in a cloud of dust."),
         "sound": "forest ambience", "cues": [(1.0, "p11_1_zip.wav")]},
    12: {"who": ["toby", "zip", "olive"],
         "summary": f"At {LOC['finish']}, Toby crosses the finish line just before Zip arrives.",
         "shot": ("[Shot 1 | 0.0-8.0s] Wide shot of the finish line. [0.0-3.5s] Toby walks through the finish "
                  "ribbon, which breaks and flutters, while Zip races up the hill behind him. [3.5-4.2s] The little "
                  "forest animals jump and cheer. [4.2-5.2s] Olive waves her red flag and says: \"Toby wins!\" "
                  "[5.2-8.0s] Zip arrives, panting, mouth open in surprise."),
         "sound": "meadow ambience", "cues": [(4.2, "p12_1_olive.wav")]},
    13: {"who": ["zip", "toby"],
         "summary": f"At {LOC['finish']}, Zip says sorry and the two become friends.",
         "shot": ("[Shot 1 | 0.0-8.0s] Medium two-shot. [0.2-3.9s] Zip, still out of breath, smiles warmly at Toby, "
                  "holds out his paw and says: \"You won, Toby! I'm sorry I laughed.\" [4.15-7.75s] Toby shakes Zip's "
                  "paw, beams and says: \"That's okay. Let's be friends!\""),
         "sound": "meadow ambience", "cues": [(0.2, "p13_1_zip.wav"), (4.15, "p13_2_toby.wav")]},
    14: {"who": ["zip", "toby"],
         "summary": f"Happy ending on {LOC['sunset']}: Zip and Toby walk home together as friends.",
         "shot": ("[Shot 1 | 0.0-8.0s] Wide side-view shot, slow camera pull-back. Only two characters in the whole "
                  "scene: ONE hare (Zip) and ONE tortoise (Toby), no other animals. Zip and Toby walk home side by "
                  "side along the path at sunset, the single hare bending down and taking tiny slow steps to stay "
                  "next to his tortoise friend, both chatting and laughing silently. Fireflies begin to glow."),
         "sound": "evening crickets, soft birdsong"},
}
NARR_AT = {1: 0.8, 6: 0.6, 8: 0.8, 10: 1.0, 14: 0.8}           # narrator start inside its part
BEDS = {2: "meadow_bed", 3: "meadow_bed", 4: "meadow_bed", 5: "meadow_bed", 7: "forest_bed", 9: "forest_bed",
        11: "forest_bed", 12: "meadow_bed", 13: "meadow_bed"}   # Force Audio parts get our own ambience
SPOT = {2: [("whoosh", 0.2)], 5: [("whoosh", 3.9), ("cheer", 4.2)], 11: [("whoosh", 3.5)], 12: [("cheer", 3.3)]}
SFX = {  # name -> (seconds, Stable Audio prompt)
    "meadow_bed": (24.0, "field recording of a sunny spring meadow, cheerful songbirds, gentle breeze in the grass, "
                         "bees buzzing softly, calm continuous ambience"),
    "forest_bed": (24.0, "field recording in a sunny forest, birds singing in the trees, leaves rustling softly, "
                         "calm continuous ambience"),
    "whoosh": (2.0, "a fast cartoon running whoosh, quick zip sound of someone dashing past, sound effect"),
    "cheer": (3.0, "a small crowd of cute little cartoon animals cheering and squeaking happily, short sound effect"),
}
MUSIC = {"theme": (130, "playful light orchestral music for a children's fable, pizzicato strings, woodblock, "
                        "bassoon and flute, bouncy and cheerful, gentle, storybook, instrumental, medium tempo")}

POST = {
    "title": "The Tortoise and the Hare 🐢🐇 | Bedtime Story for Kids | Slow and Steady Wins the Race",
    "hook": ("Zip the hare is the fastest in the whole forest, and he loves to show off! 🐇💨 When slow little Toby "
             "the tortoise asks for a race, Zip just laughs... and halfway there he lies down for a nap. 😴 "
             "Who will cross the finish line first? 🐢🏁\n"
             "A gentle 3D animated fable with read-along English subtitles, and a happy ending where the two "
             "become friends."),
    "lesson": "slow and steady wins the race, and it's never too late to say sorry.",
    "ages": "3–8",
    "based_on": 'Based on Aesop\'s fable "The Tortoise and the Hare" (public domain), retold with original characters.',
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอนและฝึกภาษา "
           "เรื่องกระต่ายกับเต่า ข้อคิด: ช้าๆ แต่มั่นคงย่อมถึงเส้นชัย"),
    "hashtags": ["thetortoiseandthehare", "bedtimestory", "kidsstory", "aesopsfables", "storiesforkids", "readalong"],
    "tags": ["the tortoise and the hare", "tortoise and hare story", "slow and steady wins the race",
             "aesop fables for kids", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "fable for kids", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน"],
    "thumb": "Zip zooming past little Toby on the race path (scene 6), big text \"SLOW AND STEADY!\"",
    "video": "the_tortoise_and_the_hare.mp4",
}
