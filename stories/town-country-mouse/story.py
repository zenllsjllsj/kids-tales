"""Kids Tales — The Town Mouse and the Country Mouse, LONG version (~6:48, 50 parts). Aesop (public domain),
original characters. Gentle for ages 3–8: the big ginger cat only chases; the mice always escape into a mouse hole.
Clover visits her cousin Monty in town, loves the feast but not the fear, goes home, and the cousins stay friends
(Monty visits the quiet countryside at the end). No people are ever shown in the big house (after bedtime); no shop
signs in town. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "tcm"
TITLE = "The Town Mouse and the Country Mouse"
SUBTITLE = "a fable by Aesop"
MORAL = "Remember: a simple home where you feel safe and happy is worth more than any feast!"
OUT_NAME = "the_town_mouse_and_the_country_mouse"
NOTE = ("Aesop, original characters. The cat only chases; the mice always escape. Clover goes home happy, and Monty "
        "comes to visit her in the countryside at the end.")
RISK = ["Mouse scale in the big house (25–38): giant table, giant cheese; the cat is huge next to them.",
        "Cat + mice in one shot (31, 37): side view, mice on the left running into a mouse hole, cat on the right.",
        "Cart ride (14–16): only the two mice in an apple basket; the horse is seen from behind, no driver visible."]

VOICES = {
    "CLOVER": ("en-GB-MaisieNeural", "-6%", "+0Hz", "anull"),                                      # country mouse
    "MONTY": ("en-GB-ThomasNeural", "-4%", "+0Hz", "rubberband=pitch=1.2:formant=shifted"),        # posh town mouse
}
COLOR = {"N": "&H0000D7FF", "CLOVER": "&H0050C050", "MONTY": "&H004040E0"}

LINES = [
    # act 1: in the countryside
    (1, "N", "Once upon a time, under the roots of a big old oak tree, lived a little country mouse named Clover."),
    (2, "N", "Her home was small and simple, but it was snug and warm."),
    (3, "N", "One sunny day, her cousin Monty came to visit, all the way from the big town."),
    (4, "MONTY", "Hello, cousin Clover! My, what a tiny little house!"),
    (5, "CLOVER", "Welcome, Monty! Come in, I've made us a lovely supper!"),
    (6, "N", "Clover put out everything she had: barley seeds, acorns, and sweet wild berries."),
    (7, "N", "Monty nibbled politely, but he wrinkled his little nose."),
    (8, "MONTY", "Is this all you eat, Clover? Seeds and berries?"),
    (9, "N", "That night, Monty could not sleep. It was far too quiet."),
    (10, "MONTY", "No lights, no music, just crickets! How do you bear it?"),
    (11, "N", "In the morning, Monty had a grand idea."),
    (12, "MONTY", "Come to town with me, Clover! I'll show you how to really live!"),
    # act 2: the journey
    (13, "CLOVER", "To the town? Oh, how exciting! Let's go!"),
    (14, "N", "The two mice hopped into a basket of apples on a farmer's cart."),
    (15, "N", "Clip, clop! Along the bumpy road they rolled, all day long."),
    (16, "N", "At last, the cart rumbled into the big town, just as the lamps were lit."),
    (17, "N", "Clover had never seen so many houses, or so many lights!"),
    (18, "MONTY", "This way, cousin! My house is the biggest on the street!"),
    (19, "N", "They squeezed under a great big door, into a great big house."),
    # act 3: the feast and the cat
    (20, "N", "Inside, everything was enormous, and everyone had gone to bed."),
    (21, "MONTY", "Ta-da! Welcome to the dining room!"),
    (22, "N", "On the long table were the leftovers of a grand dinner."),
    (23, "N", "There was cheese and cake, jelly and grapes, and a tower of tiny pastries!"),
    (24, "CLOVER", "Oh, Monty! I've never seen so much food in my whole life!"),
    (25, "N", "Clover nibbled a crumb of cheese. Then she tasted the cake. Mmm!"),
    (26, "MONTY", "Try the jelly, Clover! It wobbles!"),
    (27, "N", "But just then, the door creaked open..."),
    (28, "N", "...and in padded a big ginger cat, with eyes like yellow lamps!"),
    (29, "MONTY", "The cat! Run, Clover! Run!"),
    (30, "N", "The mice scampered across the table and leapt down to the floor."),
    (31, "N", "They dashed into a tiny mouse hole, just in time!"),
    (32, "N", "The cat pushed his paw into the hole, but he could not reach them."),
    (33, "CLOVER", "My heart is beating so fast! Does this happen every night?"),
    (34, "MONTY", "Oh, only sometimes. You get used to it!"),
    (35, "N", "When the cat had gone, the mice crept back out for dessert."),
    (36, "N", "But then, woof, woof! Two big dogs came bounding in!"),
    (37, "N", "Back into the mouse hole they ran, faster than ever!"),
    # act 4: home again
    (38, "CLOVER", "Monty, thank you for the feast, but I'm going home."),
    (39, "MONTY", "Home? But you'll miss all the cheese and cake!"),
    (40, "CLOVER", "I'd rather eat simple seeds in peace than fancy cake in fear."),
    (41, "N", "So at sunrise, Clover hopped onto a cart going back to the countryside."),
    (42, "N", "Clip, clop, clip, clop, all the way home."),
    (43, "N", "When she saw her big old oak tree, she smiled from ear to ear."),
    (44, "CLOVER", "Home, sweet home!"),
    (45, "N", "That evening, Clover ate her seeds and berries, and they tasted better than ever."),
    (46, "N", "She fell asleep to the crickets, safe and sound."),
    (47, "N", "A few weeks later, there was a knock at her door. It was Monty!"),
    (48, "MONTY", "I missed you, cousin. And I missed your quiet little home!"),
    (49, "CLOVER", "Come in, Monty! I'll make us a lovely supper!"),
    (50, "N", "And the two cousins stayed the very best of friends, in the town and in the country."),
]

BOARDS = {
    "clover": ("Clover, a small soft brown cartoon country mouse with big round ears, a pink nose, a little straw hat "
               "with a daisy on it and a green patched pinafore dress, standing on two legs with a sweet smile."),
    "monty": ("Monty, a sleek grey cartoon town mouse with big round ears, a little red waistcoat with gold buttons, a "
              "tiny black bow tie and a small top hat, standing on two legs, looking very proud."),
    "cat": ("a big fluffy ginger cartoon cat with white paws, big round yellow eyes, long whiskers and a swishing "
            "tail, standing on four legs, no clothes."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "clover": ("Clover, a small brown cartoon country mouse with a little straw hat with a daisy and a green pinafore "
               "dress"),
    "monty": ("Monty, a sleek grey cartoon town mouse with a little red waistcoat, a tiny black bow tie and a small "
              "top hat"),
    "cat": "a big fluffy ginger cartoon cat with white paws and round yellow eyes, no clothes",
}
SHORTD = {"clover": "Clover, the brown mouse in the straw hat", "monty": "Monty, the grey mouse in the top hat",
          "cat": "the big ginger cat"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

MICE = " Seen at mouse size: everything around them is huge."
NOPEOPLE = " No people anywhere."
LOC = {
    "oak": "a big old oak tree in a green field, with a little round wooden door between its roots, sunny day",
    "burrow": ("Clover's snug little burrow under the oak roots: a tiny wooden table, a bed of soft moss, a nutshell "
               "lamp and root walls"),
    "road": "a bumpy country road between green fields",
    "town": "a cobbled town street at dusk with glowing lamp posts and tall houses with lit windows, no signs",
    "house": "the hallway of a grand house at night, a huge wooden door and a polished floor, seen at mouse size",
    "dining": ("a grand dining room at night with a very long table covered in a white tablecloth and leftover food, "
               "candlesticks and tall chairs, seen at mouse size"),
}
COUNTRY, TOWN, HOUSE = "country ambience", "town ambience", "house ambience"

PARTS = {
    # ---------------- act 1: in the countryside ----------------
    1: part([], f"Opening: {LOC['oak']}.",
            "Wide establishing shot, slow push-in across the green field towards the big old oak tree; between its "
            "roots there is a little round wooden door with a tiny window, butterflies drifting past.",
            "birds, a gentle breeze, crickets", retention=EMPTY + NOBODY),
    2: part(["clover"], f"In {LOC['burrow']}, Clover at home.",
            "Medium shot. Clover the country mouse sweeps her snug little burrow with a tiny twig broom, humming, "
            "the nutshell lamp glowing warmly.", "humming, a tiny broom, crickets",
            retention=alone("clover", extra=NOBODY)),
    3: part(["monty"], f"At {LOC['oak']}, Monty arrives.",
            "Medium side view. Monty the town mouse walks from left to right across the grass towards the oak tree, "
            "carrying a tiny suitcase and lifting his feet high to keep his shoes clean." + MICE,
            "tiny footsteps, birds", retention=alone("monty", extra=NOBODY)),
    4: say(4, ["monty", "clover"], f"At {LOC['oak']}, the cousins meet.",
           "Medium side two-shot at the little round door. Monty on the left tips his top hat and looks at the tiny "
           "door with raised eyebrows; Clover on the right stands in the doorway, beaming. [{c1}] Monty says: {q}",
           COUNTRY, lead=1.0, retention=keep("monty", "clover", extra=NOBODY)),
    5: say(5, ["clover", "monty"], f"At {LOC['oak']}, Clover welcomes Monty.",
           "Medium side two-shot. Clover on the left hugs Monty, who stands stiffly on the right holding his "
           "suitcase. [{c1}] Clover says happily: {q}", COUNTRY, lead=1.0,
           retention=keep("clover", "monty", extra=NOBODY)),
    6: part(["clover"], f"In {LOC['burrow']}, Clover lays out supper.",
            "Medium shot. Clover sets the tiny wooden table with barley seeds, two acorns and a little pile of red "
            "wild berries, smiling proudly.", "tiny clinks, a happy hum", retention=alone("clover", extra=NOBODY)),
    7: part(["monty"], f"In {LOC['burrow']}, Monty nibbles politely.",
            "Medium close-up. Monty sits at the tiny table, nibbles a barley seed politely and wrinkles his little "
            "nose, trying to hide a face.", "a tiny nibble, a polite cough", retention=alone("monty", extra=NOBODY)),
    8: say(8, ["monty", "clover"], f"In {LOC['burrow']}, Monty asks about the food.",
           "Medium side two-shot at the tiny table. Monty on the left holds up a berry and peers at it; Clover on the "
           "right blinks, surprised. [{c1}] Monty asks: {q}", COUNTRY, lead=1.0,
           retention=keep("monty", "clover", extra=NOBODY)),
    9: part(["monty"], f"At night in {LOC['burrow']}, Monty can't sleep.",
            "Medium shot at night. Monty lies in a little moss bed, wide awake, staring at the ceiling, then pulls "
            "his pillow over his head.", "crickets, an owl hooting, a sigh", retention=alone("monty", extra=NOBODY)),
    10: say(10, ["monty"], f"At night in {LOC['burrow']}, Monty grumbles.",
            "Medium close-up. Monty sits up in his moss bed in his nightcap, flinging out his arms. [{c1}] He "
            "whispers: {q}", COUNTRY, lead=1.0, retention=alone("monty", extra=NOBODY)),
    11: part(["monty"], f"Morning at {LOC['oak']}, Monty's idea.",
             "Medium shot outside the round door in the morning sun. Monty gives a big sleepy yawn and rubs his eyes, "
             "then his eyes light up and he snaps his fingers with a grin. Only one mouse in the whole shot.", "birdsong, a snap", retention=alone("monty", extra=NOBODY)),
    12: say(12, ["monty", "clover"], f"At {LOC['oak']}, Monty invites Clover to town.",
            "Medium side two-shot. Monty on the left sweeps his top hat through the air in a grand bow; Clover on the "
            "right clasps her paws. [{c1}] Monty says grandly: {q}", COUNTRY, lead=1.0,
            retention=keep("monty", "clover", extra=NOBODY)),
    # ---------------- act 2: the journey ----------------
    13: say(13, ["clover"], f"At {LOC['oak']}, Clover says yes.",
            "Medium close-up. Clover jumps up and down with excitement, holding on to her straw hat. [{c1}] She "
            "squeaks: {q}", COUNTRY, lead=1.0, retention=alone("clover", extra=NOBODY)),
    14: part(["clover", "monty"], f"On {LOC['road']}, the mice hop into an apple basket.",
             "Medium side view. Clover and Monty climb into a big wicker basket full of red apples on the back of a "
             "wooden cart and peek out between the apples." + MICE,
             "creaking wood, a horse snorting", retention=keep("clover", "monty", extra=NOBODY + NOPEOPLE)),
    15: part(["clover", "monty"], f"On {LOC['road']}, the cart rolls along.",
             "Medium shot from the back of the cart. Clover and Monty bounce up and down among the red apples as the "
             "cart bumps along the country road; a brown horse's tail swishes far ahead.",
             "clip-clop hooves, creaking wheels", retention=keep("clover", "monty", extra=NOBODY + NOPEOPLE)),
    16: part([], f"At dusk, {LOC['town']}.",
             "Wide shot at dusk: a cobbled town street with glowing lamp posts and tall houses with lit windows; a "
             "wooden cart with a basket of apples rumbles in from the left.", "clip-clop hooves, a distant bell",
             retention=EMPTY + NOPEOPLE + " No signs or words anywhere."),
    17: part(["clover"], f"In {LOC['town']}, Clover stares at the lights.",
             "Medium close-up. Clover peeks out of the apple basket, her mouth open in wonder, the glowing lamps "
             "reflected in her big eyes.", "a wondering gasp, distant town sounds",
             retention=alone("clover", extra=NOBODY)),
    18: say(18, ["monty", "clover"], f"In {LOC['town']}, Monty leads the way.",
            "Medium side two-shot on the cobbles. Monty on the left points proudly towards a tall house; Clover on "
            "the right hurries after him." + MICE + " [{c1}] Monty says: {q}", TOWN, lead=1.0,
            retention=keep("monty", "clover", extra=NOBODY + NOPEOPLE)),
    19: part(["monty", "clover"], f"At {LOC['house']}, the mice squeeze under the door.",
             "Medium side view at floor level. Monty and then Clover squeeze under the gap beneath a huge wooden "
             "front door, from left to right, into a dark polished hallway." + MICE, "a squeeze, tiny footsteps",
             retention=keep("monty", "clover", extra=NOBODY + NOPEOPLE)),
    # ---------------- act 3: the feast and the cat ----------------
    20: part([], f"In {LOC['house']}, everything is enormous.",
             "Wide low shot at mouse height along the huge polished hallway: giant chair legs, a giant grandfather "
             "clock ticking, moonlight through tall windows; the house is quiet.", "a ticking clock, silence",
             retention=EMPTY + NOPEOPLE),
    21: say(21, ["monty"], f"In {LOC['dining']}, Monty shows off the dining room.",
            "Medium shot on the edge of the long table. Monty throws his arms wide like a showman, a giant silver "
            "candlestick behind him. [{c1}] He announces: {q}", HOUSE, lead=1.0,
            retention=alone("monty", extra=NOBODY + NOPEOPLE)),
    22: part([], f"In {LOC['dining']}, the leftovers of a grand dinner.",
             "Wide shot along the very long table at night: plates of leftover food, a big wedge of yellow cheese, half a "
             "chocolate cake, a wobbly red jelly and bunches of grapes in the candlelight.",
             "a ticking clock, soft candle flicker", retention=EMPTY + NOPEOPLE),
    23: part([], f"In {LOC['dining']}, a tower of pastries.",
             "Close-up at mouse height: a tall tower of tiny cream pastries, a wedge of yellow cheese with holes and "
             "a cake dusted with sugar, glowing in the candlelight.", "a magical shimmer",
             retention=EMPTY + NOPEOPLE),
    24: say(24, ["clover"], f"In {LOC['dining']}, Clover is amazed.",
            "Medium close-up on the table. Clover stands in front of a giant cheese, her paws on her cheeks, eyes "
            "huge. [{c1}] She gasps: {q}", HOUSE, lead=1.0, retention=alone("clover", extra=NOBODY)),
    25: part(["clover"], f"In {LOC['dining']}, Clover tastes the cake.",
            "Medium shot. Clover nibbles a crumb of cheese, then dips a paw into the chocolate cake and licks it, "
            "closing her eyes with delight.", "nibbling, a happy mmm", retention=alone("clover", extra=NOBODY)),
    26: say(26, ["monty", "clover"], f"In {LOC['dining']}, the wobbly jelly.",
            "Medium side two-shot. Monty on the left pokes a giant red jelly and it wobbles; Clover on the right "
            "giggles. [{c1}] Monty says: {q}", HOUSE, lead=1.0, retention=keep("monty", "clover", extra=NOBODY)),
    27: part([], f"In {LOC['dining']}, the door creaks open.",
             "Low shot across the dining room floor towards a tall wooden door: it slowly creaks open, a stripe of "
             "light falling across the floor.", "a long creak, a tense pause",
             retention=EMPTY + " Only the door moves." + NOPEOPLE),
    28: part(["cat"], f"In {LOC['dining']}, the ginger cat pads in.",
             "Medium low shot. The big fluffy ginger cat pads in through the door, tail swishing, his round yellow "
             "eyes glowing in the dark as he sniffs the air.", "soft padding paws, a low purr",
             retention=alone("cat", extra=NOBODY)),
    29: say(29, ["monty", "clover"], f"In {LOC['dining']}, Monty shouts run.",
            "Medium side two-shot on the table. Monty on the left grabs Clover's paw; Clover on the right drops her "
            "cake crumb, both with wide frightened eyes. [{c1}] Monty squeaks: {q}", HOUSE, lead=0.8,
            retention=keep("monty", "clover", extra=NOBODY)),
    30: part(["monty", "clover"], f"In {LOC['dining']}, the mice run across the table.",
             "Medium wide side view. Monty and Clover scamper from right to left along the long table between the "
             "plates, then leap down onto a chair and onto the floor. Clover's straw hat and Monty's top hat stay on their heads the "
             "whole time." + MICE, "scampering, a plate rattling",
             retention=keep("monty", "clover", extra=NOBODY)),
    31: part(["monty", "clover", "cat"], f"In {LOC['dining']}, the mice dash into a mouse hole.",
             "Wide low side view along the skirting board. On the left, Monty and Clover dash into a tiny arched "
             "mouse hole in the wall; on the right, the big ginger cat pounces just too late. Clover's straw hat and Monty's top hat stay on their heads." + MICE,
             "scampering, a pounce, a thump", retention=keep("monty", "clover", "cat", extra=NOBODY)),
    32: part(["cat"], f"In {LOC['dining']}, the cat's paw can't reach.",
             "Close-up at the tiny arched mouse hole. The ginger cat squashes his face against the wall and pokes "
             "one white paw into the hole, wiggling it, but it is far too small.", "a frustrated meow, scratching",
             retention=alone("cat", extra=NOBODY)),
    33: say(33, ["clover", "monty"], f"Inside the mouse hole, Clover trembles.",
            "Medium side two-shot inside the dark little mouse hole. Clover on the left holds her paw over her "
            "pounding heart; Monty on the right dusts off his top hat. [{c1}] Clover whispers: {q}", HOUSE, lead=1.0,
            retention=keep("clover", "monty", extra=NOBODY)),
    34: say(34, ["monty"], f"Inside the mouse hole, Monty shrugs.",
            "Medium close-up. Monty shrugs and straightens his bow tie, trying to look calm, but his whiskers are "
            "still trembling. [{c1}] He says: {q}", HOUSE, lead=1.0, retention=alone("monty", extra=NOBODY)),
    35: part(["monty", "clover"], f"In {LOC['dining']}, the mice creep back out.",
             "Medium side view on the table. Monty and Clover tiptoe from left to right back towards the cake, "
             "looking left and right nervously." + MICE, "tiptoeing, a ticking clock",
             retention=keep("monty", "clover", extra=NOBODY)),
    36: part([], f"In {LOC['dining']}, two big dogs bound in.",
             "Wide low shot: two big floppy-eared brown dogs come bounding into the dining room through the door, "
             "barking and wagging their tails, sniffing around the table legs.",
             "woof, woof, scrabbling paws",
             retention="Only two big brown dogs, no mice and no people in this shot."),
    37: part(["monty", "clover"], f"In {LOC['dining']}, back into the mouse hole.",
             "Medium wide low side view along the skirting board. Monty and Clover race from right to left and dive "
             "into the tiny arched mouse hole, Monty's top hat flying off and landing inside after them." + MICE,
             "scampering, distant barking", retention=keep("monty", "clover", extra=NOBODY)),
    # ---------------- act 4: home again ----------------
    38: say(38, ["clover", "monty"], f"Inside the mouse hole, Clover decides to go home.",
            "Medium side two-shot inside the mouse hole. Clover on the left puts on her straw hat firmly; Monty on "
            "the right looks surprised. [{c1}] Clover says: {q}", HOUSE, lead=1.0,
            retention=keep("clover", "monty", extra=NOBODY)),
    39: say(39, ["monty"], f"Inside the mouse hole, Monty can't believe it.",
            "Medium close-up. Monty throws up his paws in disbelief, his top hat askew. [{c1}] He cries: {q}", HOUSE,
            lead=1.0, retention=alone("monty", extra=NOBODY)),
    40: say(40, ["clover", "monty"], f"Inside the mouse hole, Clover explains.",
            "Medium side two-shot. Clover on the left takes Monty's paw kindly and smiles; Monty on the right listens, "
            "thinking. [{c1}] Clover says gently: {q}", HOUSE, lead=1.0,
            retention=keep("clover", "monty", extra=NOBODY)),
    41: part(["clover"], f"At sunrise in {LOC['town']}, Clover hops onto a cart.",
             "Medium side view at sunrise. Clover waves goodbye over her shoulder and hops into a basket of apples on "
             "a wooden cart." + MICE, "a creaking cart, morning birds",
             retention=alone("clover", extra=NOBODY + NOPEOPLE)),
    42: part(["clover"], f"On {LOC['road']}, Clover rides home.",
             "Medium shot from the back of the cart. Clover sits among the red apples in the morning sun, her straw "
             "hat flapping, smiling as the green fields roll past.", "clip-clop hooves, birdsong",
             retention=alone("clover", extra=NOBODY + NOPEOPLE)),
    43: part(["clover"], f"At {LOC['oak']}, Clover sees her home.",
             "Medium wide side view. Clover runs from left to right across the field towards the big old oak tree, "
             "smiling from ear to ear. Clover's straw hat stays on her head the whole time." + MICE, "running paws, birdsong",
             retention=alone("clover", extra=NOBODY)),
    44: say(44, ["clover"], f"At {LOC['oak']}, Clover is home.",
            "Medium shot at the little round door. Clover throws her arms around the oak root and hugs it, eyes "
            "closed happily. [{c1}] She sighs: {q}", COUNTRY, lead=1.0, retention=alone("clover", extra=NOBODY)),
    45: part(["clover"], f"In {LOC['burrow']}, Clover's simple supper.",
             "Medium shot. Clover sits at her tiny wooden table and munches barley seeds and red berries, humming "
             "happily, the nutshell lamp glowing.", "happy munching, crickets",
             retention=alone("clover", extra=NOBODY)),
    46: part(["clover"], f"At night in {LOC['burrow']}, Clover sleeps.",
             "Medium shot at night. Clover snuggles into her soft moss bed with a little leaf blanket and falls "
             "asleep, smiling.", "crickets, soft breathing", retention=alone("clover", extra=NOBODY)),
    47: part(["monty"], f"Weeks later at {LOC['oak']}, Monty knocks.",
             "Medium shot. Monty, holding a tiny suitcase, knocks on the little round door between the oak roots, "
             "smiling shyly.", "knock, knock, birdsong", retention=alone("monty", extra=NOBODY)),
    48: say(48, ["monty", "clover"], f"At {LOC['oak']}, Monty missed Clover.",
            "Medium side two-shot at the round door. Monty on the left takes off his top hat and smiles; Clover on "
            "the right opens the door wide with a delighted gasp. [{c1}] Monty says: {q}", COUNTRY, lead=1.0,
            retention=keep("monty", "clover", extra=NOBODY)),
    49: say(49, ["clover", "monty"], f"At {LOC['oak']}, Clover invites him in.",
            "Medium side two-shot. Clover on the left hugs Monty and pulls him by the paw towards the door; Monty on "
            "the right laughs. [{c1}] Clover says: {q}", COUNTRY, lead=1.0,
            retention=keep("clover", "monty", extra=NOBODY)),
    50: part(["clover", "monty"], f"Ending: sunset at {LOC['oak']}.",
             "Wide side view at sunset. Clover and Monty sit side by side on an oak root outside the little round "
             "door, sharing berries and watching the orange sky over the field, fireflies blinking.",
             "crickets, soft laughter, birds", retention=keep("clover", "monty", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {COUNTRY: "country_bed", TOWN: "town_bed", HOUSE: "house_bed"})
SPOT = {}
SFX = {
    "country_bed": (24.0, "field recording of a quiet countryside field, birdsong, crickets, a gentle breeze, calm "
                          "continuous ambience"),
    "town_bed": (24.0, "field recording of a quiet old town street at dusk, distant footsteps and horses, calm "
                       "continuous ambience"),
    "house_bed": (24.0, "field recording of a big quiet house at night, a slow ticking grandfather clock, calm "
                        "continuous ambience"),
}
MUSIC = {
    "theme": (108, "gentle country children's music, acoustic guitar, flute and soft fiddle, a little mouse under an "
                  "oak tree, storybook, instrumental, medium tempo"),
    "journey": (64, "bouncy travelling children's music, pizzicato strings, clarinet and woodblock clip-clops, a "
                    "cart ride to town, storybook, instrumental, medium tempo"),
    "feast": (64, "grand playful children's music, harpsichord, strings and glockenspiel, a fancy feast in a big "
                  "house, storybook, instrumental, medium tempo"),
    "cat": (96, "comic chase children's music, fast pizzicato strings, bassoon and xylophone, mice running from a "
                "cat, storybook comedy, instrumental, fast tempo"),
    "home": (80, "warm homecoming children's music, acoustic guitar, flute and strings, home sweet home, "
                 "storybook, instrumental, slow tempo"),
    "friends": (44, "happy ending children's music, fiddle, flute and acoustic guitar, two cousins at sunset, "
                    "storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "journey": 13, "feast": 20, "cat": 27, "home": 38, "friends": 47}

POST = {
    "title": "The Town Mouse and the Country Mouse 🐭🏡 | Full Bedtime Story for Kids | Home Sweet Home",
    "hook": ("Clover the country mouse lives under an old oak tree and eats seeds and berries. 🌰 Her posh cousin "
             "Monty takes her to the big town, where there's cheese, cake and wobbly jelly… 🧀🍰 and a big ginger "
             "cat! 🐱\n"
             "A long 3D animated Aesop fable with read-along English subtitles: funny chases, nobody gets caught, and "
             "a warm ending where the cousins stay best friends."),
    "lesson": "a simple home where you feel safe and happy is worth more than any feast.",
    "ages": "3–8",
    "based_on": ('Based on Aesop\'s fable "The Town Mouse and the Country Mouse" (public domain), retold with '
                 "original characters."),
    "chapters": {1: "Clover's little home", 3: "Cousin Monty visits", 13: "Off to town", 20: "The great feast",
                 27: "The ginger cat", 38: "Home sweet home", 47: "Best friends"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องหนูบ้านนอกกับหนูในเมือง ข้อคิด: บ้านเรียบง่ายที่ปลอดภัยและมีความสุข มีค่ากว่างานเลี้ยงใด ๆ"),
    "hashtags": ["townmousecountrymouse", "bedtimestory", "kidsstory", "aesopfables", "homesweethome", "readalong"],
    "tags": ["the town mouse and the country mouse", "town mouse and country mouse story", "aesop fables for kids",
             "mouse story for kids", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "หนูบ้านนอกกับหนูในเมือง"],
    "thumb": "Clover and Monty in front of a giant cheese with the ginger cat's yellow eyes behind them (scenes 24 + "
             "28), big text \"RUN!\"",
    "video": "the_town_mouse_and_the_country_mouse_tela.mp4",
}
