"""Kids Tales — The Ant and the Grasshopper, LONG version (~6:48, 50 parts). Aesop (public domain), original
characters. Kind ending for ages 3–8: Hopper says sorry, the ants share their food anyway, Hopper thanks them with
music all winter, and in spring he helps them work. Insect-scale world (grass is a forest to them); the anthill has
a little round door and a round window, never a sign. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "ag"
TITLE = "The Ant and the Grasshopper"
SUBTITLE = "a fable by Aesop"
MORAL = "Remember: work hard and plan ahead, and always be kind enough to share!"
OUT_NAME = "the_ant_and_the_grasshopper"
NOTE = ("Aesop, original characters. Kind ending: the ants share with Hopper, he plays music for them all winter, "
        "and in spring he helps them work.")
RISK = ["Three ants together (30, 44): Annie (yellow scarf), Andy (blue cap), Granny (glasses, purple shawl) side by "
        "side, exact count.",
        "Insect scale: always say 'tiny' world, giant grass blades and flowers around them.",
        "Butterflies with Hopper (15): unboarded insects, may multiply; keep to two butterflies."]

VOICES = {
    "HOPPER": ("en-US-BrianNeural", "-6%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),   # happy-go-lucky
    "ANNIE": ("en-GB-MaisieNeural", "-6%", "+0Hz", "rubberband=pitch=1.12:formant=shifted"),     # busy little ant
    "ANDY": ("en-US-ChristopherNeural", "-6%", "+0Hz", "rubberband=pitch=1.35:formant=shifted"),  # her brother
    "GRANNY": ("en-US-JennyNeural", "-16%", "+0Hz", "rubberband=pitch=0.92:formant=shifted"),    # wise old ant
}
COLOR = {"N": "&H0000D7FF", "HOPPER": "&H0050E050", "ANNIE": "&H0040D0FF", "ANDY": "&H00F0A050",
         "GRANNY": "&H00D080D0"}

LINES = [
    # act 1: summer
    (1, "N", "In a sunny meadow full of tall grass and flowers, summer had come."),
    (2, "N", "Hopper the grasshopper loved summer more than anything."),
    (3, "HOPPER", "La la la! What a beautiful day for music!"),
    (4, "N", "Not far away, Annie the ant and her brother Andy were busy, busy, busy."),
    (5, "N", "They carried seeds and grains, one by one, back to their cosy anthill."),
    (6, "HOPPER", "Hey, Annie! Andy! Come and dance with me!"),
    (7, "ANNIE", "Sorry, Hopper. We're storing food for the winter."),
    (8, "HOPPER", "Winter? Ha! Winter is ages and ages away!"),
    (9, "N", "So Hopper played his fiddle and danced all afternoon."),
    (10, "N", "But the ants kept working, even on the hottest days."),
    (11, "ANDY", "Phew! This seed is bigger than me!"),
    (12, "N", "Inside the anthill, Granny Ant counted the food stores."),
    (13, "GRANNY", "Good work, my dears. Every seed will keep us safe."),
    (14, "N", "Meanwhile, Hopper took long naps in the warm sunshine."),
    (15, "N", "He sang to the butterflies, and raced the bumblebees."),
    (16, "HOPPER", "Work, work, work! You ants never have any fun!"),
    (17, "ANNIE", "Hard work can be fun too, Hopper!"),
    # act 2: autumn
    (18, "N", "Soon, the leaves on the trees turned orange and gold."),
    (19, "N", "A chilly wind blew across the meadow."),
    (20, "N", "The ants worked even harder, carrying the very last seeds inside."),
    (21, "HOPPER", "Look at me! I can jump over the falling leaves!"),
    (22, "ANDY", "Hopper, the cold is coming! Where will you get food?"),
    (23, "HOPPER", "Oh, I'll find something. There's plenty of time!"),
    (24, "N", "But the days grew shorter, and the nights grew colder."),
    # act 3: winter
    (25, "N", "Then one morning, the whole meadow was white with snow."),
    (26, "N", "Hopper woke up shivering under a frosty leaf."),
    (27, "HOPPER", "Brrr! So cold! And my tummy is so empty!"),
    (28, "N", "He looked everywhere for food, but everything was buried under the snow."),
    (29, "N", "His fiddle strings were frozen, and he could not play a single note."),
    (30, "N", "Inside the anthill, the ants were warm and cosy by a little fire."),
    (31, "GRANNY", "Eat up, my dears. We have plenty for the whole winter."),
    (32, "N", "Out in the snow, Hopper saw a warm glow in the anthill's little window."),
    (33, "N", "He hopped to the little round door, and knocked. Knock, knock, knock."),
    # act 4: sharing
    (34, "ANNIE", "Hopper! You're freezing! What happened?"),
    (35, "HOPPER", "I played all summer, and now I have nothing to eat."),
    (36, "ANDY", "But you laughed at us for working so hard!"),
    (37, "HOPPER", "You're right, Andy. I'm sorry. I should have listened."),
    (38, "N", "Granny Ant came to the door and looked at the shivering grasshopper."),
    (39, "GRANNY", "Come inside, Hopper. We always share with a friend in need."),
    (40, "N", "Hopper warmed his toes by the fire and ate a big bowl of seed soup."),
    (41, "HOPPER", "Thank you! This is the best soup I've ever tasted!"),
    (42, "N", "When his fiddle had warmed up, Hopper had an idea."),
    (43, "HOPPER", "Let me thank you the best way I know, with music!"),
    (44, "N", "Hopper played his merriest tune, and all the ants got up to dance."),
    (45, "N", "All winter long, the anthill was full of music and laughter."),
    # act 5: spring
    (46, "N", "And when spring came, Hopper had a surprise for everyone."),
    (47, "HOPPER", "This year, I'll help you work, and I'll play music while we do it!"),
    (48, "N", "Hopper carried seeds with the ants, and they all sang as they worked."),
    (49, "ANNIE", "See, Hopper? Hard work can be fun!"),
    (50, "N", "And from then on, they worked together, played together, and shared everything."),
]

BOARDS = {
    "hopper": ("Hopper, a lanky bright-green cartoon grasshopper standing upright on his long back legs, big friendly "
               "eyes, long antennae, a tiny straw boater hat with a red band, holding a little wooden fiddle and bow, "
               "no other clothes."),
    "annie": ("Annie, a small cartoon red-brown ant standing upright, big shiny eyes, two curly antennae, a little "
              "yellow knitted scarf, no other clothes, a cheerful smile."),
    "andy": ("Andy, a small chubby cartoon red-brown ant standing upright, big eyes, two curly antennae, a little "
             "blue cap worn backwards, no other clothes, a cheeky grin."),
    "granny": ("Granny Ant, an old cartoon red-brown ant standing upright, round glasses, two curly antennae, a "
               "knitted purple shawl and a tiny walking stick, a kind smile."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "hopper": ("Hopper, a lanky bright-green cartoon grasshopper with long legs, a tiny straw boater hat with a red "
               "band and a little wooden fiddle, no other clothes"),
    "annie": "Annie, a small cartoon red-brown ant with a little yellow scarf, no other clothes",
    "andy": "Andy, a small chubby cartoon red-brown ant with a little blue cap worn backwards, no other clothes",
    "granny": "Granny Ant, an old cartoon red-brown ant with round glasses and a knitted purple shawl",
}
SHORTD = {"hopper": "Hopper, the green grasshopper in the straw hat", "annie": "Annie, the ant in the yellow scarf",
          "andy": "Andy, the ant in the blue cap", "granny": "Granny Ant with the glasses and purple shawl"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

TINY = " Seen at insect size: blades of grass and flowers tower over them like trees."
LOC = {
    "meadow": "a sunny summer meadow seen at insect size, tall grass blades, giant daisies and poppies",
    "anthill": ("a big round anthill of brown earth in the meadow, with a little round wooden door and one little "
                "round window"),
    "inside": ("the cosy room inside the anthill: earthen walls, rows of seeds and grains stacked on little shelves, "
               "a small crackling fire and a tiny wooden table"),
    "autumn": "the same meadow in autumn, orange and gold leaves drifting down, seen at insect size",
    "snow": "the same meadow deep in winter snow, frosty grass blades, grey sky, seen at insect size",
}
MEADOW, ANTHILL, WINTER = "meadow ambience", "anthill ambience", "winter ambience"

PARTS = {
    # ---------------- act 1: summer ----------------
    1: part([], f"Opening: {LOC['meadow']}.",
            "Wide establishing shot, slow glide low through the summer meadow at insect size: tall grass blades, "
            "giant daisies and red poppies sway in the warm sunshine, a big round anthill in the distance.",
            "buzzing bees, birds, a warm breeze", retention=EMPTY + NOBODY),
    2: part(["hopper"], f"In {LOC['meadow']}, Hopper on a daisy.",
            "Medium shot. Hopper the green grasshopper sits on top of a giant white daisy, his tiny straw hat tilted, "
            "and tunes his little wooden fiddle, tapping one long foot." + TINY, "a fiddle tuning, bees",
            retention=alone("hopper", extra=NOBODY)),
    3: say(3, ["hopper"], f"In {LOC['meadow']}, Hopper sings.",
           "Medium close-up. Hopper stands on the daisy and plays his little fiddle with a big happy grin, swaying "
           "from side to side. [{c1}] He sings: {q}", MEADOW, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    4: part(["annie", "andy"], f"In {LOC['meadow']}, Annie and Andy carry seeds.",
            "Medium side view. Annie the ant in her yellow scarf and Andy the ant in his blue cap walk from left to "
            "right between the tall grass blades, each carrying a big round seed over their head." + TINY,
            "tiny footsteps, a busy hum", retention=keep("annie", "andy", extra=NOBODY)),
    5: part(["annie", "andy"], f"At {LOC['anthill']}, the ants bring seeds home.",
            "Medium wide side view. Annie in her yellow scarf and Andy in his blue cap worn backwards carry their big "
            "seeds up the slope of the anthill from left to right and in through the little round wooden door. "
            "Andy's blue cap stays on his head the whole time.", "tiny footsteps, a door creak",
            retention=keep("annie", "andy", extra=NOBODY)),
    6: say(6, ["hopper"], f"In {LOC['meadow']}, Hopper calls the ants.",
           "Medium shot. Hopper leans down from his daisy and waves his fiddle bow, grinning. [{c1}] He calls: {q}",
           MEADOW, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    7: say(7, ["annie", "andy"], f"In {LOC['meadow']}, Annie says they are busy.",
           "Medium side two-shot. Annie on the left balances a big seed on her head and smiles politely; Andy on the "
           "right keeps walking with his seed. [{c1}] Annie says: {q}", MEADOW, lead=1.0,
           retention=keep("annie", "andy", extra=NOBODY)),
    8: say(8, ["hopper"], f"In {LOC['meadow']}, Hopper laughs.",
           "Medium shot. Hopper lies back on the daisy petals laughing, kicking his long legs in the air. [{c1}] He "
           "laughs: {q}", MEADOW, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    9: part(["hopper"], f"In {LOC['meadow']}, Hopper dances.",
            "Medium wide shot. Hopper jumps down and dances among the giant flowers, playing his fiddle, spinning and "
            "leaping high on his long legs." + TINY, "a jolly fiddle tune, happy hops",
            retention=alone("hopper", extra=NOBODY)),
    10: part(["annie", "andy"], f"In {LOC['meadow']} on a hot day, the ants keep working.",
             "Medium side view under a blazing sun. Annie and Andy walk from left to right with big seeds, stopping "
             "to wipe their foreheads; heat shimmers over the grass." + TINY, "cicadas, puffing, tiny footsteps",
             retention=keep("annie", "andy", extra=NOBODY)),
    11: say(11, ["andy"], f"In {LOC['meadow']}, Andy struggles with a huge seed.",
            "Medium shot. Andy the ant pushes an enormous seed, bigger than himself, up a little slope, his cap "
            "slipping, his cheeks puffed out. [{c1}] He puffs: {q}", MEADOW, lead=1.0,
            retention=alone("andy", extra=NOBODY)),
    12: part(["granny"], f"In {LOC['inside']}, Granny counts the food.",
             "Medium shot. Granny Ant in her round glasses and purple shawl walks along the shelves of seeds and "
             "grains, counting them with the tip of her tiny walking stick.", "a soft hum, the crackling fire",
             retention=alone("granny", extra=NOBODY)),
    13: say(13, ["granny", "annie"], f"In {LOC['inside']}, Granny praises the ants.",
            "Medium side two-shot. Granny Ant on the left pats Annie on the head; Annie on the right, wearing her "
            "little yellow knitted scarf, puts down her seed and beams proudly. [{c1}] Granny says warmly: {q}", ANTHILL, lead=1.0,
            retention=keep("granny", "annie", extra=NOBODY)),
    14: part(["hopper"], f"In {LOC['meadow']}, Hopper naps.",
             "Medium shot. Hopper sleeps on a big green leaf in the sunshine, his straw hat over his eyes, his fiddle "
             "resting on his tummy, snoring softly.", "soft snores, bees, a breeze",
             retention=alone("hopper", extra=NOBODY)),
    15: part(["hopper"], f"In {LOC['meadow']}, Hopper plays with butterflies.",
             "Medium wide shot. Hopper leaps from flower to flower, playing his fiddle, while two yellow butterflies "
             "flutter around him." + TINY, "fiddle music, fluttering wings, giggles",
             retention=alone("hopper", extra=" Only two yellow butterflies fly with him." + NOBODY)),
    16: say(16, ["hopper"], f"In {LOC['meadow']}, Hopper teases the ants.",
            "Medium shot. Hopper hangs upside down from a grass blade, grinning and pointing his bow off to the side. "
            "[{c1}] He teases: {q}", MEADOW, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    17: say(17, ["annie"], f"In {LOC['meadow']}, Annie answers cheerfully.",
            "Medium close-up. Annie the ant carries a seed and smiles cheerfully, her yellow scarf fluttering. [{c1}] "
            "She says brightly: {q}", MEADOW, lead=1.0, retention=alone("annie", extra=NOBODY)),
    # ---------------- act 2: autumn ----------------
    18: part([], f"Autumn: {LOC['autumn']}.",
             "Wide shot at insect size: the meadow turns orange and gold, and big crunchy leaves drift slowly down "
             "from the trees above.", "rustling leaves, a cool breeze", retention=EMPTY + NOBODY),
    19: part([], f"In {LOC['autumn']}, a chilly wind.",
             "Medium wide shot: a chilly gust of wind sweeps through the grass blades, swirling orange leaves round "
             "and round past the anthill door.", "a whooshing wind, swirling leaves", retention=EMPTY + NOBODY),
    20: part(["annie", "andy"], f"In {LOC['autumn']}, the ants carry the last seeds.",
             "Medium side view. Annie and Andy hurry from left to right through the fallen leaves, each carrying a "
             "big seed towards the anthill." + TINY, "crunching leaves, tiny footsteps, wind",
             retention=keep("annie", "andy", extra=NOBODY)),
    21: say(21, ["hopper"], f"In {LOC['autumn']}, Hopper jumps over leaves.",
            "Medium wide shot. Hopper leaps high over a falling orange leaf, laughing, his straw hat flying up and "
            "landing back on his head. [{c1}] He shouts: {q}", MEADOW, lead=1.0,
            retention=alone("hopper", extra=NOBODY)),
    22: say(22, ["andy"], f"In {LOC['autumn']}, Andy warns Hopper.",
            "Medium close-up. Andy the ant stops, holding his seed, and looks up worriedly, his blue cap pushed back. "
            "[{c1}] He calls: {q}", MEADOW, lead=1.0, retention=alone("andy", extra=NOBODY)),
    23: say(23, ["hopper"], f"In {LOC['autumn']}, Hopper doesn't worry.",
            "Medium shot. Hopper waves a hand lazily and lies back on a pile of leaves, plucking his fiddle. [{c1}] "
            "He says: {q}", MEADOW, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    24: part([], f"At dusk, {LOC['autumn']} grows cold.",
             "Wide shot at dusk: the sun sinks early behind the trees and white frost creeps across the grass "
             "blades, sparkling.", "a cold wind, a distant owl", retention=EMPTY + NOBODY),
    # ---------------- act 3: winter ----------------
    25: part([], "Winter: the meadow under deep white snow, grey sky.",
             "Wide shot, the camera gliding slowly low over the snow: the whole meadow lies under deep white snow, "
             "thin frosty grass blades poke up through it, and snowflakes fall softly from a grey sky; bare winter "
             "trees stand far away on the horizon.",
             "soft wind, falling snow", retention=EMPTY + NOBODY),
    26: part(["hopper"], f"In {LOC['snow']}, Hopper wakes up shivering.",
             "Medium shot. Hopper crawls out from under a frosty leaf, hugging himself, his teeth chattering and his "
             "antennae drooping.", "chattering teeth, wind", retention=alone("hopper", extra=NOBODY)),
    27: say(27, ["hopper"], f"In {LOC['snow']}, Hopper is cold and hungry.",
            "Medium close-up. Hopper shivers in the snow, rubbing his arms, and his tummy rumbles loudly. [{c1}] He "
            "shivers: {q}", WINTER, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    28: part(["hopper"], f"In {LOC['snow']}, Hopper searches for food.",
             "Medium side view. Hopper digs in the snow with his hands, peeks under frosty leaves and finds nothing, "
             "his shoulders sinking.", "digging in snow, a sad sigh", retention=alone("hopper", extra=NOBODY)),
    29: part(["hopper"], f"In {LOC['snow']}, the fiddle is frozen.",
             "Close-up. Hopper holds up his little wooden fiddle; thick white frost and tiny icicles cover its strings "
             "and body. He tries to play, but only a tiny squeak comes out, and he frowns sadly.", "a squeaky frozen note, wind",
             retention=alone("hopper", extra=NOBODY)),
    30: part(["annie", "andy", "granny"], f"In {LOC['inside']}, the ants eat by the fire.",
             "Medium wide side view. From left to right, Annie, Andy and Granny Ant sit at the tiny wooden table by "
             "the crackling fire, eating seed soup from little bowls and smiling.",
             "a crackling fire, spoons clinking, happy chatter",
             retention=keep("annie", "andy", "granny", extra=NOBODY)),
    31: say(31, ["granny"], f"In {LOC['inside']}, Granny says there's plenty.",
            "Medium close-up. Granny Ant ladles more soup into a little bowl and smiles over her round glasses. "
            "[{c1}] She says: {q}", ANTHILL, lead=1.0, retention=alone("granny", extra=NOBODY)),
    32: part(["hopper"], f"In {LOC['snow']}, Hopper sees the glowing window.",
             "Medium side view. Hopper trudges from left to right through the snow and stops, staring at the warm "
             "orange glow in the anthill's little round window.", "crunching snow, wind",
             retention=alone("hopper", extra=NOBODY)),
    33: part(["hopper"], f"At {LOC['anthill']} in the snow, Hopper knocks.",
             "Medium shot. Shivering Hopper stands at the little round wooden door of the snowy anthill and knocks "
             "three times, hugging his frozen fiddle.", "knock, knock, knock, wind",
             retention=alone("hopper", extra=NOBODY)),
    # ---------------- act 4: sharing ----------------
    34: say(34, ["annie", "hopper"], f"At the anthill door, Annie opens up.",
            "Medium side two-shot at the little round door. Annie on the left opens the door, warm light pouring out; "
            "shivering Hopper on the right stands in the snow. [{c1}] Annie gasps: {q}", WINTER, lead=0.8,
            retention=keep("annie", "hopper", extra=NOBODY)),
    35: say(35, ["hopper"], f"At the anthill door, Hopper admits his mistake.",
            "Medium close-up. Hopper looks down at his frozen fiddle, ashamed, snowflakes on his straw hat. [{c1}] He "
            "says quietly: {q}", WINTER, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    36: say(36, ["andy"], f"In the anthill doorway, Andy is cross.",
            "Medium shot. Andy the ant stands in the warm doorway with his arms crossed and a pout, his blue cap "
            "pushed back. [{c1}] He says: {q}", ANTHILL, lead=1.0, retention=alone("andy", extra=NOBODY)),
    37: say(37, ["hopper"], f"At the anthill door, Hopper says sorry.",
            "Medium close-up. Hopper takes off his tiny straw hat and holds it to his chest, his eyes sorry. [{c1}] He "
            "says: {q}", WINTER, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    38: part(["granny", "hopper"], f"At the anthill door, Granny looks at Hopper.",
             "Medium side two-shot at the round door. Granny Ant on the left leans on her tiny stick and looks at "
             "shivering Hopper on the right over her round glasses, then smiles softly.", "wind, a soft hum",
             retention=keep("granny", "hopper", extra=NOBODY)),
    39: say(39, ["granny", "hopper"], f"At the anthill door, Granny invites Hopper in.",
            "Medium side two-shot. Granny Ant on the left holds the door wide open and waves Hopper inside; Hopper on "
            "the right smiles with relief. [{c1}] Granny says kindly: {q}", ANTHILL, lead=1.0,
            retention=keep("granny", "hopper", extra=NOBODY)),
    40: part(["hopper"], f"In {LOC['inside']}, Hopper warms up.",
             "Medium shot. Hopper sits by the crackling fire wrapped in a little knitted blanket, wiggling his toes "
             "towards the warmth and eating from a big bowl of seed soup.", "a crackling fire, happy slurps",
             retention=alone("hopper", extra=NOBODY)),
    41: say(41, ["hopper"], f"In {LOC['inside']}, Hopper says thank you.",
            "Medium close-up. Hopper licks his lips, holds up his empty bowl and smiles gratefully, warm firelight on "
            "his green face. [{c1}] He says: {q}", ANTHILL, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    42: part(["hopper"], f"In {LOC['inside']}, the fiddle thaws.",
             "Close-up. Hopper holds his little fiddle near the fire; the frost melts off the strings in tiny drops, "
             "he plucks one string, and his eyes light up with an idea.", "dripping, a clear plucked note",
             retention=alone("hopper", extra=NOBODY)),
    43: say(43, ["hopper"], f"In {LOC['inside']}, Hopper offers music.",
            "Medium shot. Hopper stands up by the fire, tucks the fiddle under his chin and lifts his bow with a big "
            "grin. [{c1}] He says: {q}", ANTHILL, lead=1.0, retention=alone("hopper", extra=NOBODY)),
    44: part(["hopper", "annie", "andy", "granny"], f"In {LOC['inside']}, everyone dances.",
             "Medium wide side view. From left to right: Hopper plays his fiddle by the fire, and Annie, Andy and "
             "Granny Ant dance in a little circle, laughing.", "a merry fiddle tune, laughter, tapping feet",
             retention=keep("hopper", "annie", "andy", "granny", extra=NOBODY)),
    45: part(["annie", "andy"], f"In {LOC['inside']}, Annie and Andy dance.",
             "Medium side two-shot. Annie in her yellow scarf on the left and Andy in his blue cap worn backwards on "
             "the right hold hands and sway and twirl slowly in a happy dance, laughing, firelight dancing on the "
             "earthen walls. Andy's blue cap stays on his head the whole time.", "fiddle music, laughter",
             retention=keep("annie", "andy", extra=NOBODY)),
    # ---------------- act 5: spring ----------------
    46: part([], f"Spring returns to {LOC['meadow']}.",
             "Wide shot at insect size: the snow melts away, green shoots pop up and the first flowers open in the "
             "sunshine around the anthill.", "dripping snow, birdsong, buzzing bees", retention=EMPTY + NOBODY),
    47: say(47, ["hopper"], f"In {LOC['meadow']}, Hopper's surprise.",
            "Medium shot outside the anthill door. Hopper puts on his straw hat, rolls a big seed with one foot and "
            "lifts his fiddle with a grin. [{c1}] He announces: {q}", MEADOW, lead=0.8,
            retention=alone("hopper", extra=NOBODY)),
    48: part(["hopper", "annie", "andy"], f"In {LOC['meadow']}, everyone works and sings.",
             "Medium side view. From left to right, Hopper, Annie and Andy walk from left to right towards the "
             "anthill, each carrying a big seed over their head, singing together." + TINY,
             "singing, tiny footsteps, birds", retention=keep("hopper", "annie", "andy", extra=NOBODY)),
    49: say(49, ["annie", "hopper"], f"In {LOC['meadow']}, Annie smiles at Hopper.",
            "Medium side two-shot. Annie on the left puts down her seed and grins up at Hopper on the right, who "
            "laughs and nods. [{c1}] Annie says: {q}", MEADOW, lead=1.0,
            retention=keep("annie", "hopper", extra=NOBODY)),
    50: part(["hopper", "annie", "andy", "granny"], f"Ending: sunset at {LOC['anthill']}.",
             "Wide side view at sunset. From left to right, Hopper plays a soft tune on his fiddle, and Annie, Andy "
             "and Granny Ant sit together on top of the anthill, watching the pink sky over the flowers.",
             "a soft fiddle tune, crickets, birds",
             retention=keep("hopper", "annie", "andy", "granny", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {MEADOW: "meadow_bed", ANTHILL: "anthill_bed", WINTER: "winter_bed"})
SPOT = {}
SFX = {
    "meadow_bed": (24.0, "field recording of a sunny summer meadow, buzzing bees, crickets, birdsong, calm continuous "
                         "ambience"),
    "anthill_bed": (24.0, "field recording of a small cosy room with a gently crackling fireplace, calm continuous "
                          "ambience"),
    "winter_bed": (24.0, "field recording of a quiet snowy field, soft cold wind, calm continuous ambience"),
}
MUSIC = {
    "theme": (76, "cheerful summer children's music, fiddle, acoustic guitar and pizzicato strings, a happy "
                  "grasshopper in a meadow, storybook, instrumental, medium tempo"),
    "work": (80, "busy bouncy children's music, marimba, clarinet and pizzicato strings, little ants working hard, "
                 "storybook, instrumental, medium tempo"),
    "autumn": (64, "gentle autumn children's music, oboe, harp and soft strings, falling leaves and a chilly wind, "
                   "storybook, instrumental, slow tempo"),
    "winter": (80, "cold quiet winter children's music, celesta, soft piano and strings, snow and a hungry "
                   "grasshopper, storybook, instrumental, slow tempo"),
    "share": (72, "warm kind children's music, cello, harp and soft strings, friends sharing by the fire, "
                  "storybook, instrumental, slow tempo"),
    "dance": (40, "merry dancing children's music, fiddle jig, accordion and tambourine, a party in the anthill, "
                  "storybook, instrumental, fast tempo"),
    "spring": (52, "bright spring children's music, flute, fiddle and glockenspiel, working and singing together, "
                   "storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "work": 9, "autumn": 18, "winter": 25, "share": 34, "dance": 42, "spring": 46}

POST = {
    "title": "The Ant and the Grasshopper 🐜🎻 | Full Bedtime Story for Kids | Plan Ahead and Share",
    "hook": ("All summer long, Hopper the grasshopper plays his fiddle and dances 🎻 while Annie and Andy the ants "
             "carry seeds, one by one, to their cosy anthill. 🐜 \"Winter is ages away!\" laughs Hopper… until the "
             "snow comes. ❄️\n"
             "A long 3D animated Aesop fable with read-along English subtitles and a warm ending: the ants share, "
             "Hopper says sorry, and the anthill fills with music all winter."),
    "lesson": "work hard and plan ahead, and always be kind enough to share.",
    "ages": "3–8",
    "based_on": ('Based on Aesop\'s fable "The Ant and the Grasshopper" (public domain), retold with original '
                 "characters."),
    "chapters": {1: "A summer meadow", 9: "Busy little ants", 18: "Autumn", 25: "Winter",
                 34: "Knock, knock", 42: "Music in the anthill", 46: "Spring"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องมดกับตั๊กแตน ข้อคิด: ขยันและเตรียมพร้อม และรู้จักแบ่งปัน"),
    "hashtags": ["theantandthegrasshopper", "bedtimestory", "kidsstory", "aesopfables", "sharing", "readalong"],
    "tags": ["the ant and the grasshopper", "ant and grasshopper story", "aesop fables for kids", "sharing story for "
             "kids", "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "มดกับตั๊กแตน"],
    "thumb": "Hopper shivering in the snow at the anthill's glowing round door (scene 33), big text \"KNOCK KNOCK!\"",
    "video": "the_ant_and_the_grasshopper_tela.mp4",
}
