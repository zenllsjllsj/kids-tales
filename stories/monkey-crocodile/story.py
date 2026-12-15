"""Kids Tales — The Monkey and the Crocodile, LONG version (~6:48, 50 parts). Jataka / Panchatantra (public
domain), original characters. Kind ending for ages 3–8: nobody is eaten (in this version Mrs. Croc only wants Kiki
to come and live with them as her fruit picker). Kiki tricks Croc to get home safe, Croc and Mrs. Croc say sorry,
and Kiki still shares a big basket of rose apples with them, but she never rides on Croc's back again. Riverside
jungle world; the rose apple tree leans over the water, and the crocodiles live on big flat rocks in a quiet bend.
Never a sign or writing anywhere."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "mcr"
TITLE = "The Monkey and the Crocodile"
SUBTITLE = "a tale from the Jataka and the Panchatantra"
MORAL = "Remember: use your clever head to keep yourself safe, and choose friends who are kind and true!"
OUT_NAME = "the_monkey_and_the_crocodile"
NOTE = ("Jataka / Panchatantra, original characters. Kind ending: nobody is eaten; Mrs. Croc only wants a fruit "
        "picker, Croc and Mrs. Croc say sorry, and Kiki shares a big basket of fruit but stays in her tree.")
RISK = ["Kiki riding on Croc's back in the middle of the river (25-34): always a side view, Croc's head on the side "
        "he swims towards, Kiki sitting just behind his head, exact count of two.",
        "Kiki's jump from Croc's back up to a branch (35): one side view, one big arc, she grabs a low branch; Croc "
        "stays in the water.",
        "Croc and Mrs. Croc together (15-18, 45, 47, 49): Croc is chubby dark green with no clothes, Mrs. Croc is "
        "light teal-green with a pink flower hat; side by side, fixed sides, never copies.",
        "Rose apples: pink bell-shaped fruit, never confused with other fruit; the basket hangs on a green vine, no "
        "writing on it."]

VOICES = {
    "N": ("en-GB-RyanNeural", "-8%", "+0Hz", "rubberband=pitch=1.0:formant=preserved"),           # storyteller
    "KIKI": ("en-US-AnaNeural", "-6%", "+0Hz", "rubberband=pitch=1.08:formant=shifted"),           # clever monkey
    "CROC": ("en-US-GuyNeural", "-10%", "+0Hz", "rubberband=pitch=0.84:formant=shifted"),          # big crocodile
    "MRSCROC": ("en-US-AriaNeural", "-8%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),     # his wife
    "TOUCAN": ("en-US-EricNeural", "-4%", "+0Hz", "rubberband=pitch=1.15:formant=shifted"),        # chatty bird
}
COLOR = {"N": "&H0000D7FF", "KIKI": "&H0030A0FF", "CROC": "&H0040C040", "MRSCROC": "&H00C080FF",
         "TOUCAN": "&H00F0C040"}

LINES = [
    # act 1: the rose apple tree
    (1, "N", "By a sparkling river stood a tree full of sweet, pink rose apples."),
    (2, "N", "High in its branches lived Kiki, a little orange monkey."),
    (3, "KIKI", "Mmm! These rose apples are the sweetest in the whole jungle!"),
    (4, "TOUCAN", "Hello, children! I'm Toucan, and I see everything from up here!"),
    (5, "N", "One morning, a big green crocodile came swimming under the tree."),
    (6, "CROC", "Hello up there! Those fruits smell wonderful!"),
    (7, "KIKI", "Here you go, Mr. Crocodile! Catch!"),
    (8, "CROC", "Mmm! Yummy! Thank you, little monkey! I'm Croc."),
    (9, "N", "Every day, Croc came back, and every day, Kiki threw him fruit."),
    (10, "TOUCAN", "And so, a monkey and a crocodile became the best of friends!"),
    # act 2: Mrs. Croc
    (11, "N", "One evening, Croc carried some rose apples home to his wife."),
    (12, "N", "Mrs. Croc lived on the big flat rocks, wearing her flower hat."),
    (13, "MRSCROC", "Ooh! Rose apples! For me? How lovely!"),
    (14, "MRSCROC", "Mmm! So sweet! I want more, and more, and more!"),
    (15, "CROC", "My friend Kiki throws them to me every day."),
    (16, "MRSCROC", "Every day? Then why not bring the whole tree home?"),
    (17, "CROC", "Silly dear! A tree can't swim!"),
    (18, "MRSCROC", "Then bring the monkey! She can pick fruit for me, right here!"),
    (19, "CROC", "Hmm. Keep Kiki here with us? Well, all right, dear."),
    (20, "TOUCAN", "Oh dear! That is not how good friends treat each other!"),
    # act 3: into the river
    (21, "N", "The next day, Croc swam to the rose apple tree with a big smile."),
    (22, "CROC", "Kiki! Come to my house for dinner! Hop on my back!"),
    (23, "KIKI", "But I can't swim, Croc!"),
    (24, "CROC", "Don't worry! My back is like a boat. You'll be safe!"),
    (25, "N", "So Kiki climbed onto Croc's broad back, and off they went."),
    (26, "KIKI", "Wheee! The river is so big and sparkly!"),
    (27, "N", "In the middle of the river, Croc began to chatter."),
    (28, "CROC", "My wife wants you to live with us and pick fruit, forever!"),
    (29, "N", "Kiki was scared, but she stayed very still and thought hard."),
    (30, "TOUCAN", "Think, Kiki, think! A clever mind can find a way!"),
    # act 4: the clever trick
    (31, "KIKI", "Oh, Croc! I forgot my present for your wife!"),
    (32, "KIKI", "I left it up in my tree. We must go back!"),
    (33, "CROC", "A present? Oh, she will love that! Let's go back!"),
    (34, "N", "So Croc turned around and swam all the way back to the tree."),
    (35, "N", "As soon as they reached the bank, Kiki took a big jump."),
    (36, "N", "Up, up she went, onto her very favourite branch!"),
    (37, "KIKI", "Phew! Safe and sound in my tree!"),
    (38, "CROC", "Kiki? Where's the present? Come back down!"),
    (39, "KIKI", "There is no present, Croc. I just wanted to get home safely!"),
    (40, "TOUCAN", "Ha! Clever Kiki used her head to keep herself safe!"),
    # act 5: sorry and sharing
    (41, "KIKI", "You tricked me first, Croc. True friends don't trick each other."),
    (42, "N", "Croc's big cheeks turned pink, and he hung his head."),
    (43, "CROC", "You're right, Kiki. I'm so sorry. That was not kind."),
    (44, "N", "Just then, Mrs. Croc came swimming up the river, holding her flower hat."),
    (45, "MRSCROC", "Kiki, I'm sorry too. I was greedy. Can we still be friends?"),
    (46, "KIKI", "Of course! Friends can always share."),
    (47, "N", "Kiki filled a big basket with rose apples and lowered it down."),
    (48, "KIKI", "We can share fruit every day, but I'll stay up here in my tree!"),
    (49, "CROC", "Thank you, Kiki! You are the best friend ever!"),
    (50, "N", "And from then on, they shared sweet fruit every day, as friends."),
]

BOARDS = {
    "kiki": ("Kiki, a small cartoon monkey with fluffy bright orange fur, a cream-coloured face and tummy, big "
             "shiny brown eyes, round ears and a long curly tail, a little knitted green scarf around her neck, no "
             "other clothes, a bright clever smile."),
    "croc": ("Croc, a big chubby cartoon crocodile with dark green bumpy skin and a pale yellow belly, huge round "
             "googly eyes on top of his head, a very wide friendly grin with rounded blunt teeth, short stubby legs, "
             "no clothes, many times bigger than a little monkey."),
    "mrscroc": ("Mrs. Croc, a slim cartoon crocodile with smooth light teal-green skin and a cream belly, long "
                "eyelashes, a gentle smile, a big round straw hat covered in pink and white flowers on her head, no "
                "other clothes."),
    "toucan": ("Toucan, a small chatty cartoon toucan bird with glossy black feathers, a white chest, bright blue "
               "rings around his eyes and a huge curved beak striped orange, yellow and red, a tiny blue bow tie, "
               "a cheeky grin."),
}
BOARD_SEEDS = [7, 19, 42]
DESC = {
    "kiki": "Kiki, a small cartoon monkey with bright orange fur and a little green knitted scarf, no other clothes",
    "croc": ("Croc, a big chubby dark-green cartoon crocodile with huge round eyes and a wide friendly grin, no "
             "clothes"),
    "mrscroc": "Mrs. Croc, a slim light teal-green cartoon crocodile wearing a big straw hat full of pink flowers",
    "toucan": "Toucan, a small black cartoon toucan bird with a huge orange-yellow-red beak and a tiny blue bow tie",
}
SHORTD = {"kiki": "Kiki, the orange monkey in the green scarf", "croc": "Croc, the big chubby green crocodile",
          "mrscroc": "Mrs. Croc, the teal crocodile in the flower hat",
          "toucan": "Toucan, the black bird with the rainbow beak"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

SIZE = " Croc is many times bigger than little Kiki."
RIDE = " Kiki stays sitting on Croc's back the whole time, holding on with both hands."
LOC = {
    "tree": ("a big leafy rose apple tree leaning over a sparkling jungle river bank, its branches heavy with shiny "
             "pink bell-shaped rose apples, green water flowing gently below"),
    "river": "the middle of a wide sparkling jungle river, calm green water, jungle trees far away on both banks",
    "home": ("the crocodiles' home: big flat grey rocks in a quiet bend of the river, with tall reeds and lily pads "
             "all around"),
}
BANK, RIVER, ROCKS = "riverbank ambience", "river ambience", "rocks ambience"

PARTS = {
    # ---------------- act 1: the rose apple tree ----------------
    1: part([], f"Opening: {LOC['tree']}.",
            "Wide establishing shot, slow glide low over the sparkling river towards the big leafy rose apple tree "
            "on the bank; its branches hang heavy with shiny pink bell-shaped rose apples, morning sun on the water.",
            "flowing water, jungle birds, a warm breeze", retention=EMPTY + NOBODY),
    2: part(["kiki"], f"In {LOC['tree']}, Kiki in the branches.",
            "Medium shot. Kiki the little orange monkey in her green scarf swings from one branch to another by her "
            "long curly tail, then sits down among the pink rose apples.", "rustling leaves, a happy chatter",
            retention=alone("kiki", extra=NOBODY)),
    3: say(3, ["kiki"], f"In {LOC['tree']}, Kiki eats a rose apple.",
           "Medium close-up. Kiki holds a shiny pink rose apple in both hands, takes a big crunchy bite and closes "
           "her eyes with joy. [{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    4: say(4, ["toucan"], f"In {LOC['tree']}, Toucan says hello.",
           "Medium close-up. Toucan the black bird with the huge rainbow beak hops along a high branch, puffs out "
           "his white chest and winks at the camera. [{c1}] He says: {q}", BANK, lead=1.0,
           retention=alone("toucan", extra=NOBODY)),
    5: part(["croc"], f"In the river below {LOC['tree']}, Croc swims up.",
            "Medium wide side view. Croc the big chubby green crocodile swims slowly from left to right through the "
            "green water, only his huge round eyes and bumpy back above the surface, and stops under the tree.",
            "gentle splashing, flowing water", retention=alone("croc", extra=NOBODY)),
    6: say(6, ["croc"], f"In the river under {LOC['tree']}, Croc sniffs the fruit.",
           "Medium shot. Croc lifts his head out of the water, sniffs the air with a big happy grin and looks up "
           "at the branches. [{c1}] He calls: {q}", BANK, lead=1.0, retention=alone("croc", extra=NOBODY)),
    7: say(7, ["kiki", "croc"], f"At {LOC['tree']}, Kiki throws a rose apple.",
           "Medium side two-shot. Kiki on a low branch on the left leans out and tosses a pink rose apple; Croc in "
           "the water on the right opens his mouth wide to catch it." + SIZE + " [{c1}] Kiki says: {q}", BANK,
           lead=1.0, retention=keep("kiki", "croc", extra=NOBODY)),
    8: say(8, ["croc"], f"In the river under {LOC['tree']}, Croc loves the fruit.",
           "Medium close-up. Croc munches the rose apple with his cheeks bulging, his huge eyes sparkling, and "
           "waves one stubby front foot. [{c1}] He says: {q}", BANK, lead=1.0,
           retention=alone("croc", extra=NOBODY)),
    9: part(["kiki", "croc"], f"At {LOC['tree']}, every day Kiki throws fruit.",
            "Medium side two-shot. Kiki on the low branch on the left drops rose apples one by one, laughing; Croc "
            "in the water on the right catches each one and grins." + SIZE, "plops, splashes, giggles",
            retention=keep("kiki", "croc", extra=NOBODY)),
    10: say(10, ["toucan"], f"In {LOC['tree']}, Toucan tells us they are friends.",
            "Medium shot. Toucan sits on a high branch and spreads his wings proudly, his rainbow beak shining in "
            "the sun. [{c1}] He says: {q}", BANK, lead=1.0, retention=alone("toucan", extra=NOBODY)),
    # ---------------- act 2: Mrs. Croc ----------------
    11: part(["croc"], f"In {LOC['river']} at sunset, Croc carries fruit home.",
             "Medium wide side view at sunset. Croc swims from left to right across the orange-gold water with a "
             "little bundle of pink rose apples wrapped in a big green leaf balanced on his head.",
             "gentle splashing, evening birds", retention=alone("croc", extra=NOBODY)),
    12: part(["mrscroc"], f"At {LOC['home']}, Mrs. Croc waits.",
             "Medium shot. Mrs. Croc the slim teal crocodile in her big straw hat full of pink flowers lies on the "
             "flat grey rocks among the reeds and adjusts her hat, smiling.", "frogs, reeds rustling, soft water",
             retention=alone("mrscroc", extra=NOBODY)),
    13: say(13, ["mrscroc"], f"At {LOC['home']}, Mrs. Croc sees the rose apples.",
            "Medium close-up. Mrs. Croc claps her front feet together and her eyes go big and shiny as she looks "
            "at a pile of pink rose apples on the rock. [{c1}] She says: {q}", ROCKS, lead=1.0,
            retention=alone("mrscroc", extra=NOBODY)),
    14: say(14, ["mrscroc"], f"At {LOC['home']}, Mrs. Croc wants more.",
            "Medium shot. Mrs. Croc gobbles a rose apple, wiggles happily on the rock, her flower hat bouncing, and "
            "reaches for another. [{c1}] She says: {q}", ROCKS, lead=1.0,
            retention=alone("mrscroc", extra=NOBODY)),
    15: say(15, ["croc", "mrscroc"], f"At {LOC['home']}, Croc tells his wife about Kiki.",
            "Medium side two-shot on the flat rocks. Croc on the left grins proudly and points back up the river "
            "with his snout; Mrs. Croc in her flower hat on the right listens, chewing. [{c1}] Croc says: {q}",
            ROCKS, lead=1.0, retention=keep("croc", "mrscroc", extra=NOBODY)),
    16: say(16, ["croc", "mrscroc"], f"At {LOC['home']}, Mrs. Croc wants the whole tree.",
            "Medium side two-shot. Mrs. Croc on the right waves her front feet wide in a big circle; Croc on the "
            "left blinks his huge eyes in surprise. [{c1}] Mrs. Croc says: {q}", ROCKS, lead=1.0,
            retention=keep("croc", "mrscroc", extra=NOBODY)),
    17: say(17, ["croc", "mrscroc"], f"At {LOC['home']}, Croc laughs.",
            "Medium side two-shot. Croc on the left laughs, rolling onto his yellow belly on the rock; Mrs. Croc on "
            "the right taps her chin, thinking. [{c1}] Croc laughs: {q}", ROCKS, lead=1.0,
            retention=keep("croc", "mrscroc", extra=NOBODY)),
    18: say(18, ["croc", "mrscroc"], f"At {LOC['home']}, Mrs. Croc's greedy idea.",
            "Medium side two-shot. Mrs. Croc on the right lifts one front foot in the air with a sly little smile, "
            "her flower hat tilted; Croc on the left scratches his head. [{c1}] Mrs. Croc says: {q}", ROCKS,
            lead=1.0, retention=keep("croc", "mrscroc", extra=NOBODY)),
    19: say(19, ["croc"], f"At {LOC['home']}, Croc agrees, unsure.",
            "Medium close-up. Croc looks down at the water, his big grin wobbling, and slowly nods. [{c1}] He says "
            "slowly: {q}", ROCKS, lead=1.0, retention=alone("croc", extra=NOBODY)),
    20: say(20, ["toucan"], f"In the reeds by {LOC['home']}, Toucan worries.",
            "Medium shot. Toucan peeks out from behind tall reeds, shakes his rainbow beak from side to side and "
            "covers his eyes with one wing. [{c1}] He says: {q}", ROCKS, lead=1.0,
            retention=alone("toucan", extra=NOBODY)),
    # ---------------- act 3: into the river ----------------
    21: part(["croc"], f"In the river by {LOC['tree']}, Croc swims back.",
             "Medium wide side view in the morning. Croc swims from right to left towards the rose apple tree on the "
             "bank, his huge eyes and a very wide grin above the water.", "splashing, morning birds",
             retention=alone("croc", extra=NOBODY)),
    22: say(22, ["croc"], f"Under {LOC['tree']}, Croc invites Kiki.",
            "Medium shot. Croc floats beside the bank, lifts his head and pats his broad bumpy back with his tail. "
            "[{c1}] He calls: {q}", BANK, lead=1.0, retention=alone("croc", extra=NOBODY)),
    23: say(23, ["kiki"], f"In {LOC['tree']}, Kiki can't swim.",
            "Medium close-up. Kiki hugs a branch tightly, peeks down at the water and wrinkles her nose, her green "
            "scarf fluttering. [{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    24: say(24, ["croc"], f"Under {LOC['tree']}, Croc promises it's safe.",
            "Medium shot. Croc floats very still and flat like a little green boat and smiles his widest smile. "
            "[{c1}] He says: {q}", BANK, lead=1.0, retention=alone("croc", extra=NOBODY)),
    25: part(["kiki", "croc"], f"At {LOC['tree']}, Kiki climbs onto Croc's back.",
             "Medium side view at the river bank. Croc floats beside the bank, his head on the right; Kiki climbs "
             "down a low branch and sits carefully on his broad back just behind his head, then they glide off to "
             "the right." + SIZE, "gentle splashing, a little giggle",
             retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    26: say(26, ["kiki", "croc"], f"In {LOC['river']}, Kiki enjoys the ride.",
            "Medium wide side view. Croc swims from left to right across the sparkling river, his head on the "
            "right; Kiki sits on his back just behind his head and lifts one hand in the breeze, laughing." + SIZE +
            " [{c1}] Kiki says: {q}", RIVER, lead=1.0, retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    27: part(["kiki", "croc"], f"In {LOC['river']}, Croc starts to chatter.",
             "Medium side view. In the middle of the wide river, Croc swims slowly from left to right and turns his "
             "head back to talk, grinning; Kiki on his back leans forward to listen." + SIZE,
             "flowing water, a chatty mumble", retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    28: say(28, ["kiki", "croc"], f"In {LOC['river']}, Croc tells the plan.",
            "Medium side view. Croc in the middle of the river, head on the right, chatters happily without "
            "thinking; Kiki on his back freezes, her eyes going wide." + SIZE + " [{c1}] Croc says: {q}", RIVER,
            lead=1.0, retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    29: part(["kiki", "croc"], f"In {LOC['river']}, Kiki stays calm.",
             "Medium close side view. Kiki sits very still on Croc's bumpy green back, takes a slow deep breath and "
             "taps her chin with one finger, thinking hard; Croc keeps swimming slowly to the right.",
             "flowing water, a soft ticking", retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    30: say(30, ["toucan"], f"Above {LOC['river']}, Toucan cheers Kiki on.",
            "Medium shot. Toucan flaps along in the blue sky above the river, flying from left to right, and turns "
            "his rainbow beak towards the camera. [{c1}] He calls: {q}", RIVER, lead=1.0,
            retention=alone("toucan", extra=NOBODY)),
    # ---------------- act 4: the clever trick ----------------
    31: say(31, ["kiki", "croc"], f"In {LOC['river']}, Kiki has an idea.",
            "Medium side view. In the middle of the river, Kiki on Croc's back suddenly claps her hands to her "
            "cheeks as if she remembered something; Croc on the right turns his head back to her." + SIZE +
            " [{c1}] Kiki says: {q}", RIVER, lead=1.0, retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    32: say(32, ["kiki", "croc"], f"In {LOC['river']}, Kiki asks to go back.",
            "Medium side view. Kiki on Croc's back points back behind them towards the far bank, nodding with a "
            "bright smile; Croc listens, his huge eyes curious." + SIZE + " [{c1}] Kiki says: {q}", RIVER,
            lead=1.0, retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    33: say(33, ["kiki", "croc"], f"In {LOC['river']}, Croc falls for it.",
            "Medium side view. Croc grins excitedly and wiggles his tail, splashing; Kiki on his back holds on and "
            "smiles sweetly." + SIZE + " [{c1}] Croc says: {q}", RIVER, lead=1.0,
            retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    34: part(["kiki", "croc"], f"In {LOC['river']}, Croc swims back to the tree.",
             "Medium wide side view. Croc turns around and swims fast from right to left, now with his head on the "
             "left; Kiki sits on his back just behind his head, the rose apple tree coming closer on the bank." +
             SIZE, "fast splashing, rushing water", retention=keep("kiki", "croc", extra=RIDE + NOBODY)),
    35: part(["kiki", "croc"], f"At {LOC['tree']}, Kiki jumps from Croc's back.",
             "Medium wide side view at the river bank. Croc floats beside the bank with his head on the left; Kiki "
             "springs up from his back in one big happy arc and grabs a low branch of the rose apple tree with both "
             "hands. Croc stays in the water the whole time.", "a big boing, rustling leaves, a splash",
             retention=keep("kiki", "croc", extra=NOBODY)),
    36: part(["kiki"], f"In {LOC['tree']}, Kiki climbs to her branch.",
             "Medium shot. Kiki scrambles quickly up the trunk and swings onto a high branch full of pink rose "
             "apples, her long curly tail wrapping around it, her green scarf flying.",
             "quick scrambling, rustling leaves", retention=alone("kiki", extra=NOBODY)),
    37: say(37, ["kiki"], f"In {LOC['tree']}, Kiki is safe.",
            "Medium close-up. Kiki hugs the high branch, lets out a big breath and smiles with relief, her hand on "
            "her heart. [{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    38: say(38, ["croc"], f"Under {LOC['tree']}, Croc waits for the present.",
            "Medium shot. Croc floats under the tree looking up, blinking his huge round eyes, and waves one stubby "
            "foot. [{c1}] He calls: {q}", BANK, lead=1.0, retention=alone("croc", extra=NOBODY)),
    39: say(39, ["kiki"], f"In {LOC['tree']}, Kiki tells the truth.",
            "Medium shot. Kiki sits safely on her high branch, swinging her feet, and gently shakes her head. "
            "[{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    40: say(40, ["toucan"], f"In {LOC['tree']}, Toucan cheers.",
            "Medium shot. Toucan lands on a branch, laughs and taps the side of his head with one wing, his rainbow "
            "beak open wide. [{c1}] He cheers: {q}", BANK, lead=1.0, retention=alone("toucan", extra=NOBODY)),
    # ---------------- act 5: sorry and sharing ----------------
    41: say(41, ["kiki"], f"In {LOC['tree']}, Kiki speaks kindly but firmly.",
            "Medium close-up. Kiki looks down from her branch with a calm, kind face and wags one finger gently. "
            "[{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    42: part(["croc"], f"Under {LOC['tree']}, Croc feels ashamed.",
             "Medium close-up. Croc's big green cheeks blush pink, his wide grin disappears, and he slowly lowers "
             "his head until his chin touches the water.", "a soft sad sigh, gentle water",
             retention=alone("croc", extra=NOBODY)),
    43: say(43, ["croc"], f"Under {LOC['tree']}, Croc says sorry.",
            "Medium shot. Croc looks up at the tree with big sorry eyes, holding his stubby front feet together. "
            "[{c1}] He says softly: {q}", BANK, lead=1.0, retention=alone("croc", extra=NOBODY)),
    44: part(["mrscroc"], f"In the river near {LOC['tree']}, Mrs. Croc arrives.",
             "Medium wide side view. Mrs. Croc swims from right to left up the river towards the tree, holding her "
             "big flower hat on her head with one front foot, looking worried and sorry.",
             "gentle splashing, birds", retention=alone("mrscroc", extra=NOBODY)),
    45: say(45, ["croc", "mrscroc"], f"Under {LOC['tree']}, Mrs. Croc says sorry too.",
            "Medium side two-shot in the water under the tree. Croc on the left and Mrs. Croc in her flower hat on "
            "the right float side by side; Mrs. Croc takes off her hat and holds it to her chest, looking up. "
            "[{c1}] Mrs. Croc says: {q}", BANK, lead=0.8, retention=keep("croc", "mrscroc", extra=NOBODY)),
    46: say(46, ["kiki"], f"In {LOC['tree']}, Kiki forgives them.",
            "Medium shot. Kiki smiles warmly on her branch and picks up a big woven basket, filling it with pink "
            "rose apples. [{c1}] She says brightly: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    47: part(["kiki", "croc", "mrscroc"], f"At {LOC['tree']}, Kiki lowers the basket.",
             "Medium wide side view. Kiki on a low branch on the left lowers a big basket of pink rose apples on a "
             "long green vine; in the water on the right, Croc and then Mrs. Croc in her flower hat float side by "
             "side and reach up for it." + SIZE, "a creaking vine, happy gasps",
             retention=keep("kiki", "croc", "mrscroc", extra=NOBODY)),
    48: say(48, ["kiki"], f"In {LOC['tree']}, Kiki stays in her tree.",
            "Medium close-up. Kiki sits comfortably on her branch, pats the tree trunk beside her and gives a "
            "cheeky wink. [{c1}] She says: {q}", BANK, lead=1.0, retention=alone("kiki", extra=NOBODY)),
    49: say(49, ["croc", "mrscroc"], f"Under {LOC['tree']}, the crocodiles say thank you.",
            "Medium side two-shot in the water. Croc on the left and Mrs. Croc in her flower hat on the right hold "
            "the basket of rose apples between them and smile up at the tree. [{c1}] Croc says: {q}", BANK,
            lead=1.0, retention=keep("croc", "mrscroc", extra=NOBODY)),
    50: part(["kiki", "toucan", "croc", "mrscroc"], f"Ending: sunset at {LOC['tree']}.",
             "Wide side view at sunset. From left to right: Kiki and Toucan sit together on a branch of the rose "
             "apple tree, eating fruit, while Croc and Mrs. Croc in her flower hat float in the pink-gold water "
             "below, sharing the basket and smiling up at them.", "soft water, crickets, evening birds",
             retention=keep("kiki", "toucan", "croc", "mrscroc", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {BANK: "bank_bed", RIVER: "river_bed", ROCKS: "rocks_bed"})
SPOT = {}
SFX = {
    "bank_bed": (24.0, "field recording of a sunny jungle riverbank, gently flowing water, rustling leaves, tropical "
                       "birdsong, calm continuous ambience"),
    "river_bed": (24.0, "field recording out in the middle of a wide calm river, soft lapping water, a light breeze, "
                        "distant birds, calm continuous ambience"),
    "rocks_bed": (24.0, "field recording of a quiet river bend at evening, reeds rustling, frogs croaking softly, "
                        "gentle water, calm continuous ambience"),
}
MUSIC = {
    "theme": (88, "bright sunny children's music, marimba, ukulele and flute, a little monkey in a fruit tree by a "
                  "sparkling jungle river, storybook, instrumental, medium tempo"),
    "playful": (88, "playful bouncy children's music, bassoon, pizzicato strings and xylophone, a silly crocodile "
                    "couple at home, storybook, instrumental, medium tempo"),
    "tense": (88, "gentle suspense children's music, soft timpani, low strings and harp, a ride across a wide "
                  "river, curious and a little worried but never scary, storybook, instrumental, slow tempo"),
    "clever": (88, "sneaky clever children's music, clarinet, pizzicato strings and woodblock, a smart little "
                   "monkey's plan, storybook, instrumental, medium tempo"),
    "warm": (88, "warm kind children's music, cello, harp, soft strings and gentle marimba, friends saying sorry "
                 "and sharing at sunset, storybook, instrumental, slow tempo"),
}
MUSIC_AT = {"theme": 1, "playful": 11, "tense": 21, "clever": 31, "warm": 41}

POST = {
    "title": "The Monkey and the Crocodile 🐒🐊 | Full Bedtime Story for Kids | Be Clever and Choose True Friends",
    "hook": ("Every day, Kiki the little monkey throws sweet rose apples to her friend Croc the crocodile 🍎🐊. But "
             "Mrs. Croc wants Kiki to come and pick fruit for her, forever! 😮 In the middle of the river, Kiki "
             "needs a clever plan…\n"
             "A long 3D animated tale from the Jataka and the Panchatantra with read-along English subtitles and a "
             "gentle ending: nobody gets hurt, the crocodiles say sorry, and Kiki still shares her fruit."),
    "lesson": "use your clever head to keep yourself safe, and choose friends who are kind and true.",
    "ages": "3–8",
    "based_on": ('Based on the traditional tale "The Monkey and the Crocodile" from the Jataka tales and the '
                 "Panchatantra (public domain), retold with original characters."),
    "chapters": {1: "The rose apple tree", 11: "Mrs. Croc's idea", 21: "Into the river",
                 31: "Kiki's clever trick", 41: "Sorry and sharing"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องลิงกับจระเข้ ข้อคิด: ใช้ปัญญาเอาตัวรอด และเลือกเพื่อนที่ดี"),
    "hashtags": ["themonkeyandthecrocodile", "bedtimestory", "kidsstory", "jatakatales", "panchatantra",
                 "readalong"],
    "tags": ["the monkey and the crocodile", "monkey and crocodile story", "panchatantra stories for kids",
             "jataka tales for kids", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ลิงกับจระเข้"],
    "thumb": "Kiki leaping from Croc's back up to a branch of the rose apple tree (scene 35), big text \"JUMP, KIKI!\"",
    "video": "the_monkey_and_the_crocodile_tela.mp4",
}
