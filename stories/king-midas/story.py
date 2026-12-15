"""Kids Tales — King Midas and the Golden Touch, LONG version (~6:48, 50 parts). Greek myth (Ovid, public domain),
original characters. Gentle for ages 4–8: a friendly little wizard grants the wish; roses, bread and milk turn to
gold; Princess Daisy is a golden statue for only a few moments (parts 33–43), then river water washes the gold away
and everything comes back. Gold changes are shown as a shine spreading from his fingertips. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "km"
TITLE = "King Midas and the Golden Touch"
SUBTITLE = "a Greek myth"
MORAL = "Remember: the people we love are worth more than all the gold in the world!"
OUT_NAME = "king_midas_and_the_golden_touch"
NOTE = ("Greek myth, original characters. A friendly wizard grants the wish; Daisy is gold only for a short moment, "
        "and the river water brings her and the roses back.")
RISK = ["Gold spreading (17, 19, 21, 25, 27, 33): a shine spreading from his fingertips; may need re-rolls.",
        "Daisy as a gold statue (33–36, 44): she is still and shiny gold, the same pose, same dress shape.",
        "Glimmer appears in twinkling light (9–10, 37): he is in the shot from frame 1, the sparkles fade."]

VOICES = {
    "MIDAS": ("en-US-GuyNeural", "-8%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),        # the king
    "DAISY": ("en-GB-MaisieNeural", "-4%", "+0Hz", "anull"),                                       # his daughter
    "GLIMMER": ("en-GB-RyanNeural", "-18%", "+0Hz", "rubberband=pitch=0.82:formant=preserved"),    # old wizard
}
COLOR = {"N": "&H0000D7FF", "MIDAS": "&H0000C0FF", "DAISY": "&H00C080F0", "GLIMMER": "&H00F0C080"}

LINES = [
    # act 1: a king who loved gold
    (1, "N", "Once upon a time, there was a king named Midas, who loved gold more than anything."),
    (2, "N", "Every day, he went down to his treasure room to count his golden coins."),
    (3, "MIDAS", "One hundred, two hundred... Oh, how I love my gold!"),
    (4, "N", "King Midas had a little daughter named Daisy, who loved flowers more than anything."),
    (5, "DAISY", "Papa! Come and see the roses! They smell so sweet!"),
    (6, "MIDAS", "Not now, Daisy. I'm busy counting."),
    (7, "N", "Daisy sighed, and went to play in the garden all by herself."),
    (8, "MIDAS", "If only I had more gold. Much, much more!"),
    (9, "N", "Suddenly, the treasure room filled with twinkling light."),
    (10, "N", "There stood a little old wizard with a long silver beard and a hat covered in stars."),
    # act 2: the wish
    (11, "GLIMMER", "Good evening, King Midas. I can grant you one wish."),
    (12, "MIDAS", "I wish that everything I touch turns to gold!"),
    (13, "GLIMMER", "Are you sure? Be careful what you wish for."),
    (14, "MIDAS", "Yes, yes! I'm quite sure!"),
    (15, "GLIMMER", "Very well. At sunrise, your wish will come true."),
    (16, "N", "The next morning, King Midas woke up and touched his bedpost."),
    (17, "N", "Ting! It turned to shining gold!"),
    (18, "MIDAS", "It worked! Ha ha! It really worked!"),
    (19, "N", "He touched his chair, his table, and his slippers. Ting! Ting! Ting!"),
    (20, "N", "Everything he touched turned to gold."),
    # act 3: gold, gold, gold
    (21, "N", "He ran into the garden and touched the roses. Ting! They turned to gold."),
    (22, "MIDAS", "Golden roses! Aren't they beautiful?"),
    (23, "N", "But golden roses have no sweet smell at all."),
    (24, "N", "Then King Midas sat down for breakfast, feeling very hungry."),
    (25, "N", "He picked up some bread. Ting! It turned into a hard, golden lump."),
    (26, "MIDAS", "Oh no! I can't eat gold!"),
    (27, "N", "An apple, ting! Some milk, ting! All gold!"),
    (28, "MIDAS", "My tummy is rumbling, but everything turns to gold!"),
    (29, "N", "Just then, Daisy came running in, holding a golden rose and crying."),
    (30, "DAISY", "Papa! My roses are hard and cold, and they don't smell!"),
    # act 4: the golden statue
    (31, "MIDAS", "Don't cry, Daisy. Come here, my darling."),
    (32, "N", "Without thinking, King Midas gave his daughter a big hug."),
    (33, "N", "Ting! Daisy turned into a shining golden statue."),
    (34, "MIDAS", "Daisy? Daisy! Oh no! What have I done?"),
    (35, "N", "The king held his golden daughter, and he cried and cried."),
    (36, "MIDAS", "I don't want gold! I want my Daisy back!"),
    (37, "N", "The twinkling light came again, and there was the little wizard."),
    (38, "GLIMMER", "So, King Midas, do you still love gold more than anything?"),
    (39, "MIDAS", "No! I'd give away all my gold to have my daughter back!"),
    (40, "GLIMMER", "Then go to the river, and wash your hands in the water."),
    # act 5: the river
    (41, "N", "King Midas ran to the river, and plunged his hands into the cool water."),
    (42, "N", "The gold washed away from his fingers like sparkling sand."),
    (43, "N", "He filled a jug with river water and ran back to the castle."),
    (44, "N", "He poured the water over Daisy, and the gold melted away."),
    (45, "DAISY", "Papa? Why am I all wet?"),
    (46, "MIDAS", "Daisy! You're back! I'm so sorry!"),
    (47, "N", "Then he sprinkled water on the roses, and they bloomed, soft and sweet again."),
    (48, "N", "From that day on, King Midas shared his gold with everyone in his kingdom."),
    (49, "MIDAS", "Come, Daisy! Let's smell the roses together!"),
    (50, "N", "And every morning, King Midas and Daisy smelled the roses together, happier than ever."),
]

BOARDS = {
    "midas": ("King Midas, a plump cartoon king with a curly brown beard, rosy cheeks, a tall gold crown, a red "
              "velvet robe with white fur trim and gold rings on his fingers, standing."),
    "daisy": ("Princess Daisy, a 6-year-old cartoon girl with curly golden-red hair, a daisy-chain crown, a pale "
              "yellow dress with little white flowers and green shoes, standing with a sweet smile."),
    "glimmer": ("Glimmer, a little old cartoon wizard with a very long silver beard, twinkly blue eyes, a tall "
                "pointed midnight-blue hat and robe covered in silver stars, holding a crooked wooden wand, "
                "standing."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "midas": "King Midas, a plump cartoon king with a curly brown beard, a tall gold crown and a red velvet robe",
    "daisy": ("Princess Daisy, a 6-year-old cartoon girl with curly golden-red hair, a daisy-chain crown and a pale "
              "yellow dress"),
    "glimmer": ("Glimmer, a little old cartoon wizard with a long silver beard and a midnight-blue hat and robe "
                "covered in silver stars"),
}
SHORTD = {"midas": "King Midas in the red robe", "daisy": "Princess Daisy in the yellow dress",
          "glimmer": "Glimmer the little wizard"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

STATUE = (" Daisy is a shining gold statue: she stays perfectly still in the same pose, and everything about her is "
          "gold.")
LOC = {
    "castle": "a grand sandy-coloured palace with golden domes on a hill above a blue river, sunny day",
    "treasure": ("the king's treasure room deep in the palace: mountains of gold coins, golden cups, open treasure "
                 "chests and flickering torches"),
    "bedroom": "the king's bedroom with a big four-poster bed, morning sunlight through tall windows",
    "garden": "the palace rose garden with red and pink rose bushes, a fountain and stone paths",
    "dining": "the palace breakfast hall with a long table of bread, apples, honey and a jug of milk",
    "river": "a sparkling blue river with smooth stones and willow trees below the palace",
}
PALACE, GARDEN, RIVER = "palace ambience", "garden ambience", "river ambience"

PARTS = {
    # ---------------- act 1: a king who loved gold ----------------
    1: part([], f"Opening: {LOC['castle']}.",
            "Wide establishing shot, slow push-in towards the grand palace with golden domes gleaming in the "
            "sunshine on the hill above the blue river.", "birds, a gentle breeze, distant bells",
            retention=EMPTY + NOBODY),
    2: part(["midas"], f"In {LOC['treasure']}, the king counts gold.",
            "Medium shot. King Midas sits on a mountain of gold coins in the torchlight, scooping up coins and "
            "letting them trickle through his fingers with a greedy smile.", "clinking coins, a happy hum",
            retention=alone("midas", extra=NOBODY)),
    3: say(3, ["midas"], f"In {LOC['treasure']}, the king loves his gold.",
           "Medium close-up. King Midas hugs a big golden cup to his cheek and kisses it. [{c1}] He sighs happily: "
           "{q}", PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    4: part(["daisy"], f"In {LOC['garden']}, Daisy smells the roses.",
            "Medium shot. Princess Daisy skips along the stone path, leans into a red rose bush and breathes in the "
            "smell with her eyes closed, smiling.", "birdsong, a happy sniff, the fountain",
            retention=alone("daisy", extra=NOBODY)),
    5: say(5, ["daisy"], f"In {LOC['treasure']}, Daisy calls her papa.",
           "Medium shot at the treasure room door. Princess Daisy peeks in, holding a red rose, and waves eagerly. "
           "[{c1}] She calls: {q}", PALACE, lead=1.0, retention=alone("daisy", extra=NOBODY)),
    6: say(6, ["midas"], f"In {LOC['treasure']}, the king is too busy.",
           "Medium close-up. King Midas doesn't look up from his coins and waves one hand without looking. [{c1}] "
           "He mutters: {q}", PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    7: part(["daisy"], f"In {LOC['garden']}, Daisy plays alone.",
            "Medium wide shot. Princess Daisy sits alone on the edge of the fountain, sighs and makes a daisy chain "
            "by herself.", "the fountain, a soft sigh, birds", retention=alone("daisy", extra=NOBODY)),
    8: say(8, ["midas"], f"In {LOC['treasure']}, the king wants more.",
           "Medium shot. King Midas stands on top of his pile of gold and stretches his arms out wide, dreaming. "
           "[{c1}] He says: {q}", PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    9: part(["midas"], f"In {LOC['treasure']}, twinkling light.",
            "Medium shot. Silver sparkles swirl through the treasure room and King Midas spins round, shielding his "
            "eyes from the bright twinkling light.", "a magical twinkle, a whoosh",
            retention=alone("midas", extra=NOBODY)),
    10: part(["glimmer"], f"In {LOC['treasure']}, Glimmer the wizard.",
             "Medium shot. Glimmer the little wizard stands on a treasure chest as the last sparkles fade, smiling "
             "under his long silver beard, holding his crooked wand.", "a soft chime, fading sparkles",
             retention=alone("glimmer", extra=NOBODY)),
    # ---------------- act 2: the wish ----------------
    11: say(11, ["glimmer", "midas"], f"In {LOC['treasure']}, the wizard offers a wish.",
            "Medium side two-shot. Glimmer on the left bows and twirls his wand; King Midas on the right stares with "
            "his mouth open. [{c1}] Glimmer says: {q}", PALACE, lead=1.0,
            retention=keep("glimmer", "midas", extra=NOBODY)),
    12: say(12, ["midas"], f"In {LOC['treasure']}, the king's wish.",
            "Medium close-up. King Midas rubs his hands together, his eyes shining greedily. [{c1}] He says: {q}",
            PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    13: say(13, ["glimmer"], f"In {LOC['treasure']}, the wizard warns him.",
            "Medium close-up. Glimmer raises one bushy eyebrow and wags a finger, his twinkly eyes serious. [{c1}] "
            "He says: {q}", PALACE, lead=1.0, retention=alone("glimmer", extra=NOBODY)),
    14: say(14, ["midas"], f"In {LOC['treasure']}, the king insists.",
            "Medium shot. King Midas nods his head up and down so fast his crown wobbles. [{c1}] He says: {q}",
            PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    15: say(15, ["glimmer"], f"In {LOC['treasure']}, the wish is granted.",
            "Medium shot. Glimmer waves his wand in a circle; a ribbon of golden sparkles swirls round and round. "
            "[{c1}] He says: {q}", PALACE, lead=1.0, retention=alone("glimmer", extra=NOBODY)),
    16: part(["midas"], f"Morning in {LOC['bedroom']}, the king wakes.",
             "Medium shot. King Midas wakes up in his nightcap in the big four-poster bed, stretches, and reaches "
             "out one finger towards the wooden bedpost.", "a big yawn, birds outside",
             retention=alone("midas", extra=NOBODY)),
    17: part(["midas"], f"In {LOC['bedroom']}, the bedpost turns to gold.",
             "Close shot. King Midas's fingertip touches the brown wooden bedpost, and shining gold spreads out from "
             "his finger all the way up the post.", "a bright ting, a magical shimmer",
             retention=alone("midas", extra=NOBODY)),
    18: say(18, ["midas"], f"In {LOC['bedroom']}, it worked.",
            "Medium shot. King Midas jumps out of bed in his nightcap and does a happy dance. [{c1}] He laughs: {q}",
            PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    19: part(["midas"], f"In {LOC['bedroom']}, gold everywhere.",
             "Medium wide shot. King Midas taps his chair, his table and his slippers one after another, and each "
             "one turns to shining gold with a flash.", "ting, ting, ting, delighted laughter",
             retention=alone("midas", extra=NOBODY)),
    20: part([], f"In {LOC['bedroom']}, a golden room.",
             "Wide shot of the bedroom: the bedpost, the chair, the table and a pair of slippers all shine bright "
             "gold in the morning sunlight.", "a magical shimmer", retention=EMPTY + NOBODY),
    # ---------------- act 3: gold, gold, gold ----------------
    21: part(["midas"], f"In {LOC['garden']}, the roses turn to gold.",
             "Medium shot. King Midas touches a red rose bush, and gold spreads from his fingers over every rose "
             "and leaf until the whole bush shines.", "ting, a magical shimmer, birds",
             retention=alone("midas", extra=NOBODY)),
    22: say(22, ["midas"], f"In {LOC['garden']}, golden roses.",
            "Medium close-up. King Midas admires a golden rose, turning it in his fingers proudly. [{c1}] He says: "
            "{q}", GARDEN, lead=1.0, retention=alone("midas", extra=NOBODY)),
    23: part(["midas"], f"In {LOC['garden']}, no smell.",
             "Close-up. King Midas sniffs the golden rose, sniffs again, and frowns; nothing.", "two sniffs, a "
             "puzzled hmm", retention=alone("midas", extra=NOBODY)),
    24: part(["midas"], f"In {LOC['dining']}, breakfast time.",
             "Medium shot. King Midas sits down at the long breakfast table, tucks a napkin into his collar and "
             "licks his lips, his tummy rumbling.", "a rumbling tummy, clinking plates",
             retention=alone("midas", extra=NOBODY)),
    25: part(["midas"], f"In {LOC['dining']}, golden bread.",
             "Close shot. King Midas picks up a soft bread roll, and it turns to hard shining gold in his hand with "
             "a clunk.", "ting, a heavy clunk", retention=alone("midas", extra=NOBODY)),
    26: say(26, ["midas"], f"In {LOC['dining']}, he can't eat gold.",
            "Medium close-up. King Midas tries to bite the golden roll, hurts his teeth and drops it with a clang. "
            "[{c1}] He cries: {q}", PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    27: part(["midas"], f"In {LOC['dining']}, gold, gold, gold.",
             "Medium shot. King Midas grabs a red apple and a cup of milk; the apple turns to gold, and the milk "
             "turns to a solid gold lump in the cup.", "ting, ting, a frustrated groan",
             retention=alone("midas", extra=NOBODY)),
    28: say(28, ["midas"], f"In {LOC['dining']}, a hungry king.",
            "Medium close-up. King Midas holds his rumbling tummy and looks at the golden food, close to tears. "
            "[{c1}] He groans: {q}", PALACE, lead=1.0, retention=alone("midas", extra=NOBODY)),
    29: part(["daisy"], f"In {LOC['dining']}, Daisy runs in crying.",
             "Medium side view. Princess Daisy runs in from the left, holding a stiff golden rose, tears rolling "
             "down her cheeks.", "running footsteps, sobs", retention=alone("daisy", extra=NOBODY)),
    30: say(30, ["daisy"], f"In {LOC['dining']}, Daisy's roses.",
            "Medium close-up. Princess Daisy holds up the golden rose, her lip wobbling. [{c1}] She sobs: {q}",
            PALACE, lead=1.0, retention=alone("daisy", extra=NOBODY)),
    # ---------------- act 4: the golden statue ----------------
    31: say(31, ["midas", "daisy"], f"In {LOC['dining']}, the king opens his arms.",
            "Medium side two-shot. King Midas on the left kneels down and opens his arms wide; Princess Daisy on the "
            "right sniffs and steps towards him. [{c1}] He says gently: {q}", PALACE, lead=1.0,
            retention=keep("midas", "daisy", extra=NOBODY)),
    32: part(["midas", "daisy"], f"In {LOC['dining']}, a big hug.",
             "Medium side two-shot. King Midas on the left hugs Princess Daisy on the right tightly, his eyes "
             "closed.", "a soft hug, a sniff", retention=keep("midas", "daisy", extra=NOBODY)),
    33: part(["midas", "daisy"], f"In {LOC['dining']}, Daisy turns to gold.",
             "Medium side two-shot. In the king's arms, shining gold spreads over Princess Daisy from her shoulders "
             "to her toes, and she becomes perfectly still.", "a bright ting, a magical shimmer, silence",
             retention=keep("midas", "daisy", extra=STATUE + NOBODY)),
    34: say(34, ["midas", "daisy"], f"In {LOC['dining']}, the king is horrified.",
            "Medium side two-shot. King Midas on the left lets go and stares at golden Princess Daisy on the right, "
            "his hands shaking. [{c1}] He gasps: {q}", PALACE, lead=0.8,
            retention=keep("midas", "daisy", extra=STATUE + NOBODY)),
    35: part(["midas", "daisy"], f"In {LOC['dining']}, the king cries.",
             "Medium side two-shot. King Midas on the left kneels beside golden Princess Daisy on the right, his "
             "crown on the floor, crying big tears.", "soft sobs, a sad violin",
             retention=keep("midas", "daisy", extra=STATUE + NOBODY)),
    36: say(36, ["midas"], f"In {LOC['dining']}, he wants Daisy back.",
            "Medium close-up. King Midas looks up at the ceiling with tears on his cheeks and calls out. [{c1}] He "
            "cries: {q}", PALACE, lead=0.8, retention=alone("midas", extra=NOBODY)),
    37: part(["glimmer"], f"In {LOC['dining']}, the wizard returns.",
             "Medium shot. Glimmer the little wizard stands by the table as silver sparkles fade around him, his "
             "face kind but serious.", "a magical twinkle, a soft chime",
             retention=alone("glimmer", extra=NOBODY)),
    38: say(38, ["glimmer", "midas"], f"In {LOC['dining']}, the wizard asks.",
            "Medium side two-shot. Glimmer on the left leans on his wand; King Midas on the right wipes his eyes. "
            "[{c1}] Glimmer asks: {q}", PALACE, lead=1.0, retention=keep("glimmer", "midas", extra=NOBODY)),
    39: say(39, ["midas"], f"In {LOC['dining']}, the king has learned.",
            "Medium close-up. King Midas clasps his hands and shakes his head hard, tears flying. [{c1}] He cries: "
            "{q}", PALACE, lead=0.8, retention=alone("midas", extra=NOBODY)),
    40: say(40, ["glimmer"], f"In {LOC['dining']}, go to the river.",
            "Medium shot. Glimmer smiles kindly and points his wand towards the window and the river beyond. "
            "[{c1}] He says: {q}", PALACE, lead=1.0, retention=alone("glimmer", extra=NOBODY)),
    # ---------------- act 5: the river ----------------
    41: part(["midas"], f"At {LOC['river']}, hands in the water.",
             "Medium side view. King Midas runs from left to right down to the riverbank, kneels and plunges both "
             "hands into the sparkling water.", "running, a splash, flowing water",
             retention=alone("midas", extra=NOBODY)),
    42: part(["midas"], f"At {LOC['river']}, the gold washes away.",
             "Close shot of his hands in the clear water: shining gold flakes wash off his fingers like sparkling "
             "sand and drift away downstream.", "flowing water, a gentle shimmer",
             retention=alone("midas", extra=" Only his hands are seen." + NOBODY)),
    43: part(["midas"], f"At {LOC['river']}, filling the jug.",
             "Medium shot. King Midas fills a clay jug with river water, then runs from left to right back up the "
             "path towards the palace.", "gurgling water, running footsteps",
             retention=alone("midas", extra=NOBODY)),
    44: part(["midas", "daisy"], f"In {LOC['dining']}, the gold melts away.",
             "Medium side two-shot. King Midas on the left pours the jug of water over golden Princess Daisy on the "
             "right, and the gold melts away like honey, showing her golden-red hair and yellow dress again.",
             "pouring water, a magical shimmer", retention=keep("midas", "daisy", extra=NOBODY)),
    45: say(45, ["daisy"], f"In {LOC['dining']}, Daisy wakes up.",
            "Medium close-up. Princess Daisy blinks, shakes water out of her curls and looks down at her dripping "
            "dress, puzzled. [{c1}] She asks: {q}", PALACE, lead=1.0, retention=alone("daisy", extra=NOBODY)),
    46: say(46, ["midas", "daisy"], f"In {LOC['dining']}, a real hug.",
            "Medium side two-shot. King Midas on the left hugs Princess Daisy on the right and spins her round, "
            "laughing and crying at once. [{c1}] He cries: {q}", PALACE, lead=0.8,
            retention=keep("midas", "daisy", extra=NOBODY)),
    47: part(["midas", "daisy"], f"In {LOC['garden']}, the roses come back.",
             "Medium side two-shot. King Midas on the left sprinkles water from the jug over the golden rose bush, "
             "and the roses turn soft and red again; Princess Daisy on the right claps.",
             "sprinkling water, a shimmer, birdsong", retention=keep("midas", "daisy", extra=NOBODY)),
    48: part(["midas"], f"At the palace gate, the king shares his gold.",
             "Medium shot at the palace gate. King Midas, smiling, holds out a treasure chest of gold coins and "
             "tips it into the hands reaching in from the edge of the frame.", "clinking coins, happy cheers",
             retention=alone("midas", extra=" Only hands come in from the edges of the frame.")),
    49: say(49, ["midas", "daisy"], f"In {LOC['garden']}, smelling the roses.",
            "Medium side two-shot. King Midas on the left takes Princess Daisy's hand on the right and leads her "
            "towards the red roses. [{c1}] He says: {q}", GARDEN, lead=1.0,
            retention=keep("midas", "daisy", extra=NOBODY)),
    50: part(["midas", "daisy"], f"Ending: {LOC['garden']} at sunset.",
             "Wide side view at sunset. King Midas on the left and Princess Daisy on the right lean into the red "
             "rose bush together, breathing in the sweet smell, the palace domes glowing behind them.",
             "birdsong, the fountain, happy laughter", retention=keep("midas", "daisy", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {PALACE: "palace_bed", GARDEN: "garden_bed", RIVER: "river_bed"})
SPOT = {}
SFX = {
    "palace_bed": (24.0, "field recording of a big quiet palace room, soft echo, a crackling torch, calm continuous "
                         "ambience"),
    "garden_bed": (24.0, "field recording of a sunny palace rose garden, birdsong, a trickling fountain, calm "
                         "continuous ambience"),
    "river_bed": (24.0, "field recording of a gentle river over smooth stones, birds in willow trees, calm "
                        "continuous ambience"),
}
MUSIC = {
    "gold": (74, "grand greedy children's music, brass, harpsichord and glockenspiel, a king counting gold coins, "
                 "storybook, instrumental, medium tempo"),
    "wish": (64, "magical mysterious children's music, celesta, harp and soft strings, a little wizard grants a "
                 "wish, storybook, instrumental, slow tempo"),
    "touch": (72, "sparkly excited children's music, glockenspiel, pizzicato strings and flute, everything turns to "
                  "gold, storybook, instrumental, medium tempo"),
    "hungry": (72, "comic worried children's music, bassoon, tuba and pizzicato strings, a hungry king who cannot "
                   "eat gold, storybook comedy, instrumental, medium tempo"),
    "statue": (80, "sad gentle children's music, solo cello, piano and soft strings, a king who has learned his "
                   "lesson, storybook, instrumental, slow tempo"),
    "river": (56, "hopeful rising children's music, harp, flute and strings, magic river water washes the gold "
                  "away, storybook, instrumental, medium tempo"),
    "roses": (44, "warm happy ending children's music, flute, harp and strings, a father and daughter in a rose "
                  "garden, storybook, instrumental, slow tempo"),
}
MUSIC_AT = {"gold": 1, "wish": 9, "touch": 16, "hungry": 24, "statue": 32, "river": 41, "roses": 47}

POST = {
    "title": "King Midas and the Golden Touch 👑✨ | Full Bedtime Story for Kids | Love Is Worth More Than Gold",
    "hook": ("King Midas loves gold more than anything… so when a little wizard grants him one wish, he wishes "
             "that everything he touches turns to GOLD! ✨ His bed, his roses, his breakfast… ting, ting, ting! 🍎 "
             "But then he hugs his daughter Daisy. 😮\n"
             "A long 3D animated Greek myth with read-along English subtitles and a gentle ending: magic river "
             "water washes the gold away, and the king learns what really matters."),
    "lesson": "the people we love are worth more than all the gold in the world.",
    "ages": "4–8",
    "based_on": ('Based on the Greek myth of King Midas and the golden touch (public domain), retold with original '
                 "characters and a gentle ending."),
    "chapters": {1: "A king who loved gold", 9: "The wish", 16: "The golden touch", 24: "A golden breakfast",
                 32: "Daisy", 41: "The magic river", 47: "Sweet roses"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องพระราชาไมดาสกับสัมผัสทองคำ ข้อคิด: คนที่เรารักมีค่ากว่าทองคำทั้งโลก"),
    "hashtags": ["kingmidas", "bedtimestory", "kidsstory", "greekmyths", "goldentouch", "readalong"],
    "tags": ["king midas", "king midas golden touch", "the golden touch story", "greek myths for kids",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "พระราชาไมดาส"],
    "thumb": "King Midas holding a shining golden rose with gold spreading from his fingers (scene 21), big text "
             "\"TING!\"",
    "video": "king_midas_and_the_golden_touch_tela.mp4",
}
