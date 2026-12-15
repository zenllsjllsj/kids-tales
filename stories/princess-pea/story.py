"""Kids Tales — The Princess and the Pea, LONG version (~6:48, 50 parts). Hans Christian Andersen (public domain),
original characters. For ages 3–8, with a kindness twist: two fussy princesses are rude to Toby the page boy;
Princess Mira arrives soaked in a storm and is kind to everyone; the Queen still does her famous pea test (twenty
mattresses, twenty quilts), but the Prince chooses Mira for her kind heart. The pea ends up in the castle museum.
Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "pp"
TITLE = "The Princess and the Pea"
SUBTITLE = "a fairy tale by Hans Christian Andersen"
MORAL = "Remember: a kind heart matters more than a crown or a fancy title!"
OUT_NAME = "the_princess_and_the_pea"
NOTE = ("Andersen, original characters. Twist: the Prince picks Mira because she is kind to Toby the page boy, not "
        "because of the pea. Twenty mattresses and twenty quilts, and the pea goes to the castle museum.")
RISK = ["The mattress tower (25–28, 31–34): one very tall stack of colourful mattresses with a long ladder; keep the "
        "same stack in every shot.",
        "Princess Mira wet (17–22) then dry (28 on): say 'soaking wet' only in the storm shots.",
        "Wedding (45): bride and groom side by side, Toby holding the train behind; exact count three."]

VOICES = {
    "LEO": ("en-US-AndrewNeural", "-6%", "+0Hz", "rubberband=pitch=1.05:formant=preserved"),       # young prince
    "QUEEN": ("en-GB-LibbyNeural", "-12%", "+0Hz", "rubberband=pitch=0.9:formant=preserved"),      # regal queen
    "MIRA": ("en-US-JennyNeural", "-6%", "+0Hz", "rubberband=pitch=1.08:formant=shifted"),         # kind princess
    "TOBY": ("en-US-AnaNeural", "-2%", "+0Hz", "rubberband=pitch=1.05:formant=shifted"),           # page boy
    "PRISSY": ("en-US-AriaNeural", "-4%", "+0Hz", "rubberband=pitch=1.12:formant=shifted"),        # whiny princess
    "SNOOTY": ("en-GB-MaisieNeural", "-8%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),    # bossy princess
}
COLOR = {"N": "&H0000D7FF", "LEO": "&H00F0A050", "QUEEN": "&H00C060C0", "MIRA": "&H00F0D060",
         "TOBY": "&H0050C050", "PRISSY": "&H00C080F0", "SNOOTY": "&H004040E0"}

LINES = [
    # act 1: looking for a real princess
    (1, "N", "Once upon a time, in a castle on a hill, lived a kind young prince named Leo."),
    (2, "N", "Prince Leo wanted to marry a princess, but she had to be a real princess."),
    (3, "QUEEN", "A real princess is gentle, and very, very delicate, my dear."),
    (4, "LEO", "But how will we know, Mother? Every princess says she's real!"),
    (5, "N", "The first princess to visit was Princess Prissy, who arrived in a golden coach."),
    (6, "PRISSY", "Ugh! This castle is far too small! And where is my tea?"),
    (7, "N", "She scolded the servants, stamped her feet, and complained all day long."),
    (8, "LEO", "Hmm. She wears a crown, but she isn't very kind."),
    (9, "N", "The next was Princess Snooty, who never once said please or thank you."),
    (10, "SNOOTY", "Carry my bags, boy! All twelve of them! Hurry up!"),
    # act 2: the storm
    (11, "N", "Little Toby the page boy wobbled under the pile of heavy bags."),
    (12, "TOBY", "Oof! Yes, Your Highness!"),
    (13, "N", "Princess Snooty left the next day, and the prince sighed a big sigh."),
    (14, "LEO", "I'll never find a real princess."),
    (15, "N", "Then one night, a terrible storm came. Thunder roared, and the rain poured down."),
    (16, "N", "Suddenly, there was a knock at the castle gate. Knock, knock, knock!"),
    (17, "N", "Toby opened the gate, and there stood a girl, soaking wet from head to toe."),
    (18, "MIRA", "Sorry to wake you! I'm Princess Mira. My carriage is stuck!"),
    (19, "N", "Water dripped from her hair and ran down into her shoes."),
    (20, "TOBY", "A princess? But she looks like a drowned kitten!"),
    # act 3: the pea
    (21, "N", "But Princess Mira just smiled, and helped Toby push the heavy gate shut."),
    (22, "MIRA", "There! Thank you for letting me in, Toby."),
    (23, "QUEEN", "A real princess, is she? We shall see about that."),
    (24, "N", "The Queen went to the guest room, and put one tiny green pea on the bed."),
    (25, "N", "Then she piled twenty mattresses on top of the pea."),
    (26, "N", "And on top of the mattresses, she piled twenty fluffy feather quilts!"),
    (27, "QUEEN", "Only a real princess could feel a pea through all of that!"),
    (28, "N", "Princess Mira climbed up a very tall ladder, all the way to the top."),
    (29, "MIRA", "Goodness! What a tall bed! Goodnight, everyone!"),
    (30, "N", "She snuggled down under the quilts, and the castle went quiet."),
    # act 4: a terrible night
    (31, "N", "But Princess Mira tossed, and turned, and wriggled all night long."),
    (32, "MIRA", "Ouch! Something is poking me!"),
    (33, "N", "She tried lying on her left side, then her right side, then upside down!"),
    (34, "N", "In the morning, she climbed down the ladder with very sleepy eyes."),
    (35, "QUEEN", "Good morning, my dear! How did you sleep?"),
    (36, "MIRA", "Thank you for the lovely bed. But I hardly slept a wink!"),
    (37, "MIRA", "There was something small and hard in it, and now I'm achy all over!"),
    (38, "N", "The Queen clapped her hands with joy."),
    (39, "QUEEN", "Only a real princess could feel one tiny pea through twenty mattresses!"),
    (40, "N", "But Prince Leo had already made up his mind."),
    # act 5: a kind heart
    (41, "LEO", "Mother, I don't need a pea. I saw how kind she was!"),
    (42, "LEO", "Princess Mira, will you stay with us, and one day marry me?"),
    (43, "MIRA", "Yes! But first, let's have some breakfast. I'm starving!"),
    (44, "N", "Everyone laughed, and Toby brought a huge stack of pancakes."),
    (45, "N", "Soon there was a grand wedding, and Toby carried the princess's long silk train."),
    (46, "TOBY", "She's the kindest princess in the whole world!"),
    (47, "N", "And the tiny green pea? The Queen put it in a glass box in the castle museum."),
    (48, "QUEEN", "There it is, the most famous pea in the kingdom!"),
    (49, "N", "You can still see it there today, unless somebody has eaten it!"),
    (50, "N", "And Prince Leo and Princess Mira lived happily ever after, kind to everyone they met."),
]

BOARDS = {
    "leo": ("Prince Leo, a kind young cartoon prince with wavy blond hair, a small gold crown, a royal blue tunic "
            "with gold buttons, a short red cape, white trousers and brown boots, standing with a gentle smile."),
    "mira": ("Princess Mira, a young cartoon princess with long curly dark-brown hair, warm brown skin, a small "
             "silver tiara and a simple sky-blue travelling dress with a white collar, standing with a kind smile."),
    "queen": ("the Queen, a tall elegant cartoon queen with silver-grey hair piled high, a tall gold crown, round "
              "spectacles and a long purple velvet gown, standing with a proud, curious look."),
    "toby": ("Toby, a small 9-year-old cartoon page boy with red hair, freckles, a green-and-gold page's tunic, "
             "green tights and a little green cap with a feather, standing with a cheeky smile."),
    "prissy": ("Princess Prissy, a fussy cartoon princess with tall pink candy-floss hair, a huge sparkly crown, a "
               "puffy bright-pink ball gown and a pouting face, standing with her nose in the air."),
    "snooty": ("Princess Snooty, a bossy cartoon princess with a sleek black bob, a pointy silver crown, a stiff "
               "emerald-green gown with a high collar, holding a fan, standing with a sneer."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "leo": "Prince Leo, a young cartoon prince with wavy blond hair, a small gold crown, a royal blue tunic and a red cape",
    "mira": ("Princess Mira, a young cartoon princess with long curly dark-brown hair, warm brown skin, a small silver "
             "tiara and a sky-blue dress"),
    "queen": "the Queen, a tall cartoon queen with silver-grey hair, a tall gold crown, round spectacles and a purple gown",
    "toby": "Toby, a small cartoon page boy with red hair, freckles and a green-and-gold tunic with a feathered cap",
    "prissy": "Princess Prissy, a fussy cartoon princess with tall pink hair, a huge sparkly crown and a puffy pink gown",
    "snooty": "Princess Snooty, a bossy cartoon princess with a sleek black bob, a pointy silver crown and an emerald gown",
}
SHORTD = {"leo": "Prince Leo in the blue tunic", "mira": "Princess Mira in the sky-blue dress",
          "queen": "the Queen in the purple gown", "toby": "Toby the red-haired page boy",
          "prissy": "Princess Prissy in the pink gown", "snooty": "Princess Snooty in the emerald gown"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

STACK = ("one very tall bed made of twenty colourful mattresses and twenty fluffy quilts piled up almost to the "
         "ceiling, with a long wooden ladder leaning against it")
WET = " Princess Mira is soaking wet, her hair dripping."
LOC = {
    "castle": "a white fairy-tale castle with blue pointed towers on a green hill, sunny day",
    "hall": ("the castle's great hall with red carpet, tall windows, gold candlesticks and two thrones, no writing "
             "anywhere"),
    "steps": "the castle's front steps and courtyard, a golden coach by the steps",
    "gate": "the castle's big wooden gate at night in a thunderstorm, pouring rain, a lantern swinging",
    "room": "the castle guest bedroom: stone walls, a tall arched window, candles and a high ceiling",
    "breakfast": "a sunny castle breakfast room with a round table, a white tablecloth and flowers",
    "museum": "a small castle museum room with a velvet rope and a glass box on a marble stand, no labels",
}
CASTLE, STORM, NIGHT = "castle ambience", "storm ambience", "night ambience"

PARTS = {
    # ---------------- act 1: looking for a real princess ----------------
    1: part([], f"Opening: {LOC['castle']}.",
            "Wide establishing shot, slow push-in up the green hill towards the white fairy-tale castle with blue "
            "pointed towers, flags fluttering in the sunshine.", "birds, flags flapping, distant trumpets",
            retention=EMPTY + NOBODY),
    2: part(["leo"], f"In {LOC['hall']}, Prince Leo dreams.",
            "Medium shot. Prince Leo stands at a tall window of the great hall, looking out dreamily, his red cape "
            "moving softly.", "a soft sigh, birds outside", retention=alone("leo", extra=NOBODY)),
    3: say(3, ["queen", "leo"], f"In {LOC['hall']}, the Queen explains.",
           "Medium side two-shot. The Queen on the left lifts one finger wisely and peers over her round spectacles; "
           "Prince Leo on the right listens. [{c1}] The Queen says: {q}", CASTLE, lead=1.0,
           retention=keep("queen", "leo", extra=NOBODY)),
    4: say(4, ["leo", "queen"], f"In {LOC['hall']}, Leo wonders.",
           "Medium side two-shot. Prince Leo on the left throws up his hands, puzzled; the Queen on the right taps "
           "her chin. [{c1}] Leo says: {q}", CASTLE, lead=1.0, retention=keep("leo", "queen", extra=NOBODY)),
    5: part(["prissy"], f"At {LOC['steps']}, Princess Prissy arrives.",
            "Medium side view. Princess Prissy steps down from the golden coach with her nose in the air, her puffy "
            "pink gown bouncing.", "a coach door, a haughty hmph", retention=alone("prissy", extra=NOBODY)),
    6: say(6, ["prissy"], f"In {LOC['hall']}, Prissy complains.",
           "Medium close-up. Princess Prissy looks around the great hall with a sour pout and flaps her hand. [{c1}] "
           "She whines: {q}", CASTLE, lead=1.0, retention=alone("prissy", extra=NOBODY)),
    7: part(["prissy"], f"In {LOC['hall']}, Prissy stamps her feet.",
            "Medium shot. Princess Prissy stamps her feet, crosses her arms and turns her back with a huff, her tall "
            "pink hair wobbling.", "stamping, a loud huff", retention=alone("prissy", extra=NOBODY)),
    8: say(8, ["leo"], f"In {LOC['hall']}, Leo isn't impressed.",
           "Medium close-up. Prince Leo raises one eyebrow and shakes his head slowly. [{c1}] He says quietly: {q}",
           CASTLE, lead=1.0, retention=alone("leo", extra=NOBODY)),
    9: part(["snooty"], f"At {LOC['steps']}, Princess Snooty arrives.",
            "Medium side view. Princess Snooty sweeps up the castle steps from left to right, fanning herself, "
            "without looking at anyone.", "swishing skirts, a fan", retention=alone("snooty", extra=NOBODY)),
    10: say(10, ["snooty"], f"At {LOC['steps']}, Snooty gives orders.",
            "Medium close-up. Princess Snooty snaps her fan shut and points it down the steps with a sneer. [{c1}] "
            "She snaps: {q}", CASTLE, lead=0.8, retention=alone("snooty", extra=NOBODY)),
    # ---------------- act 2: the storm ----------------
    11: part(["toby"], f"At {LOC['steps']}, Toby carries the bags.",
             "Medium side view. Toby the page boy wobbles up the steps from left to right under a tall swaying tower "
             "of fancy bags and hatboxes.", "wobbling, puffing, a hatbox bump",
             retention=alone("toby", extra=NOBODY)),
    12: say(12, ["toby"], f"At {LOC['steps']}, Toby puffs.",
            "Medium close-up. Toby peeks out from behind the tower of bags, his cap crooked, and gives a brave "
            "little smile. [{c1}] He puffs: {q}", CASTLE, lead=1.0, retention=alone("toby", extra=NOBODY)),
    13: part(["leo"], f"In {LOC['hall']}, Leo sighs.",
             "Medium shot. Prince Leo slumps down on the steps of the throne, his chin in his hands, and sighs a big "
             "sigh.", "a big sigh, a ticking clock", retention=alone("leo", extra=NOBODY)),
    14: say(14, ["leo"], f"In {LOC['hall']}, Leo gives up hope.",
            "Medium close-up. Prince Leo looks up sadly at the tall window, where grey clouds are gathering. [{c1}] "
            "He sighs: {q}", CASTLE, lead=1.0, retention=alone("leo", extra=NOBODY)),
    15: part([], f"At night, {LOC['castle']} in a storm.",
             "Wide shot of the castle at night in a terrible storm: lightning flashes behind the towers, rain pours "
             "down in sheets and the flags whip in the wind.", "thunder, pouring rain, howling wind",
             retention=EMPTY + NOBODY),
    16: part([], f"At {LOC['gate']}, a knock.",
             "Close shot of the big wooden gate in the pouring rain: the iron knocker bangs three times, and the "
             "lantern above it swings in the wind.", "knock, knock, knock, thunder, rain",
             retention=EMPTY + " Only the knocker and the lantern move." + NOBODY),
    17: part(["toby", "mira"], f"At {LOC['gate']}, a soaking wet girl.",
             "Medium side two-shot at the open gate. Toby on the left holds up a lantern; Princess Mira on the right "
             "stands in the pouring rain, soaking wet from head to toe, shivering but smiling." + WET,
             "pouring rain, thunder, a creaking gate", retention=keep("toby", "mira", extra=NOBODY)),
    18: say(18, ["mira"], f"At {LOC['gate']}, Mira introduces herself.",
            "Medium close-up in the rain. Princess Mira pushes her wet curls out of her eyes and gives a polite "
            "little curtsy." + WET + " [{c1}] She says: {q}", STORM, lead=0.8,
            retention=alone("mira", extra=NOBODY)),
    19: part(["mira"], f"At {LOC['gate']}, dripping wet.",
             "Close shot. Water drips from Princess Mira's hair and tiara and pours out of her shoe as she lifts one "
             "foot, and she giggles." + WET, "dripping, squelching, a giggle",
             retention=alone("mira", extra=NOBODY)),
    20: say(20, ["toby"], f"At {LOC['gate']}, Toby isn't sure.",
            "Medium close-up. Toby squints at her, holding up his lantern, rain dripping off his feathered cap. "
            "[{c1}] He whispers: {q}", STORM, lead=1.0, retention=alone("toby", extra=NOBODY)),
    # ---------------- act 3: the pea ----------------
    21: part(["toby", "mira"], f"At {LOC['gate']}, Mira helps shut the gate.",
             "Medium side two-shot. Toby on the left and Princess Mira on the right push the heavy wooden gate shut "
             "together against the wind and rain, leaning with their shoulders." + WET,
             "wind, rain, a heavy thud", retention=keep("toby", "mira", extra=NOBODY)),
    22: say(22, ["mira", "toby"], f"Inside the gate, Mira thanks Toby.",
            "Medium side two-shot under the dry archway. Princess Mira on the left smiles warmly and shakes Toby's "
            "hand; Toby on the right blushes." + WET + " [{c1}] She says: {q}", STORM, lead=1.0,
            retention=keep("mira", "toby", extra=NOBODY)),
    23: say(23, ["queen"], f"In {LOC['hall']}, the Queen has an idea.",
            "Medium close-up by candlelight. The Queen taps her spectacles and smiles a secret little smile. [{c1}] "
            "She says: {q}", CASTLE, lead=1.0, retention=alone("queen", extra=NOBODY)),
    24: part(["queen"], f"In {LOC['room']}, the tiny pea.",
             "Medium close-up. The Queen holds one tiny green pea on her open palm towards the camera, then places "
             "it carefully in the middle of the bare wooden bed.", "a tiny tap, a sly hum",
             retention=alone("queen", extra=NOBODY)),
    25: part([], f"In {LOC['room']}, twenty mattresses.",
             "Wide shot. Colourful mattresses, striped, spotted and flowery, pile up one on top of another on the "
             "bed, higher and higher towards the ceiling.", "soft thumps, a magical shimmer",
             retention=EMPTY + " Only the mattresses move." + NOBODY),
    26: part([], f"In {LOC['room']}, twenty quilts.",
             f"Wide low-angle shot of {STACK}; fluffy feather quilts float down onto the top of the pile.",
             "soft whooshes, a feather puff", retention=EMPTY + NOBODY),
    27: say(27, ["queen"], f"In {LOC['room']}, the Queen admires her test.",
            f"Medium low-angle shot. The Queen stands at the foot of {STACK}, hands on her hips, looking up with a "
            "satisfied smile. [{c1}] She says: {q}", CASTLE, lead=1.0, retention=alone("queen", extra=NOBODY)),
    28: part(["mira"], f"In {LOC['room']}, Mira climbs the ladder.",
             f"Wide low-angle side view of {STACK}. Princess Mira, now dry in a white nightgown and her tiara, "
             "climbs the ladder rung by rung towards the top.", "creaking ladder rungs",
             retention=alone("mira", extra=NOBODY)),
    29: say(29, ["mira"], f"In {LOC['room']}, Mira at the top.",
            "Medium shot at the top of the tall stack of mattresses near the ceiling. Princess Mira in her white "
            "nightgown peeks over the edge, laughs and waves down. [{c1}] She calls: {q}", NIGHT, lead=1.0,
            retention=alone("mira", extra=NOBODY)),
    30: part([], f"At night, {LOC['castle']} sleeps.",
             "Wide shot of the castle at night after the storm: the clouds have gone, the moon shines and one by one "
             "the candlelit windows go dark.", "crickets, a soft breeze, an owl", retention=EMPTY + NOBODY),
    # ---------------- act 4: a terrible night ----------------
    31: part(["mira"], f"In {LOC['room']}, tossing and turning.",
             "Medium shot on top of the mattresses in the moonlight. Princess Mira tosses and turns under the "
             "quilts, flopping from side to side, her curls everywhere.", "rustling quilts, grumbles",
             retention=alone("mira", extra=NOBODY)),
    32: say(32, ["mira"], f"In {LOC['room']}, something pokes her.",
            "Medium close-up. Princess Mira sits bolt upright in bed, rubbing her back, her eyes wide. [{c1}] She "
            "cries: {q}", NIGHT, lead=0.8, retention=alone("mira", extra=NOBODY)),
    33: part(["mira"], f"In {LOC['room']}, upside down.",
             "Medium shot. Princess Mira tries lying on her left side, then her right side, then lies upside down "
             "with her feet on the pillow, frowning.", "rustling quilts, comic boings",
             retention=alone("mira", extra=NOBODY)),
    34: part(["mira"], f"Morning in {LOC['room']}, climbing down.",
             f"Wide side view of {STACK} in the morning sun. Princess Mira climbs slowly down the ladder, yawning, "
             "her hair messy.", "a big yawn, creaking rungs, birds", retention=alone("mira", extra=NOBODY)),
    35: say(35, ["queen", "mira"], f"In {LOC['breakfast']}, the Queen asks.",
            "Medium side two-shot. The Queen on the left leans forward eagerly; sleepy Princess Mira on the right "
            "sits down at the table. [{c1}] The Queen asks: {q}", CASTLE, lead=1.0,
            retention=keep("queen", "mira", extra=NOBODY)),
    36: say(36, ["mira"], f"In {LOC['breakfast']}, Mira answers politely.",
            "Medium close-up. Princess Mira smiles politely through a big yawn, dark rings under her eyes. [{c1}] "
            "She says: {q}", CASTLE, lead=1.0, retention=alone("mira", extra=NOBODY)),
    37: say(37, ["mira"], f"In {LOC['breakfast']}, achy all over.",
            "Medium shot. Princess Mira rubs her back and stretches her stiff arms with a funny wince. [{c1}] She "
            "says: {q}", CASTLE, lead=1.0, retention=alone("mira", extra=NOBODY)),
    38: part(["queen"], f"In {LOC['breakfast']}, the Queen is delighted.",
             "Medium shot. The Queen claps her hands with joy, her spectacles bouncing on her nose, and does a "
             "little happy jig.", "clapping, a delighted laugh", retention=alone("queen", extra=NOBODY)),
    39: say(39, ["queen"], f"In {LOC['breakfast']}, the pea test worked.",
            "Medium close-up. The Queen throws her arms wide with a beaming smile. [{c1}] She cries: {q}", CASTLE,
            lead=0.8, retention=alone("queen", extra=NOBODY)),
    40: part(["leo"], f"In {LOC['breakfast']}, Leo smiles.",
             "Medium close-up. Prince Leo watches Princess Mira across the room and smiles warmly, his mind made "
             "up.", "a soft harp, birds", retention=alone("leo", extra=NOBODY)),
    # ---------------- act 5: a kind heart ----------------
    41: say(41, ["leo", "queen"], f"In {LOC['breakfast']}, Leo explains.",
            "Medium side two-shot. Prince Leo on the left puts a hand on his heart; the Queen on the right looks "
            "surprised. [{c1}] Leo says: {q}", CASTLE, lead=1.0, retention=keep("leo", "queen", extra=NOBODY)),
    42: say(42, ["leo", "mira"], f"In {LOC['breakfast']}, Leo asks Mira.",
            "Medium side two-shot. Prince Leo on the left bows and holds out his hand; Princess Mira on the right "
            "covers her smile with both hands. [{c1}] He asks: {q}", CASTLE, lead=1.0,
            retention=keep("leo", "mira", extra=NOBODY)),
    43: say(43, ["mira", "leo"], f"In {LOC['breakfast']}, Mira says yes.",
            "Medium side two-shot. Princess Mira on the left takes his hand and laughs; Prince Leo on the right "
            "grins. [{c1}] She laughs: {q}", CASTLE, lead=1.0, retention=keep("mira", "leo", extra=NOBODY)),
    44: part(["toby"], f"In {LOC['breakfast']}, a stack of pancakes.",
             "Medium shot. Toby the page boy marches in carrying a huge wobbly stack of pancakes dripping with honey, "
             "grinning.", "laughter, a wobble", retention=alone("toby", extra=NOBODY)),
    45: part(["leo", "mira", "toby"], f"In {LOC['hall']}, the wedding.",
             "Medium wide side view in the great hall full of flowers. Prince Leo on the left and Princess Mira in a "
             "white wedding gown on the right walk side by side down the red carpet; Toby walks behind them "
             "holding her long silk train.", "wedding bells, a harp, rose petals",
             retention=keep("leo", "mira", "toby", extra=NOBODY)),
    46: say(46, ["toby"], f"In {LOC['hall']}, Toby is proud.",
            "Medium close-up. Toby holds the silk train and beams with pride, rose petals in his hair. [{c1}] He "
            "says: {q}", CASTLE, lead=1.0, retention=alone("toby", extra=NOBODY)),
    47: part([], f"In {LOC['museum']}, the pea in a glass box.",
             "Close shot. A tiny green pea sits on a red velvet cushion inside a glass box on a marble stand, "
             "glowing under a little spotlight.", "a magical shimmer, an echoing room",
             retention=EMPTY + NOBODY),
    48: say(48, ["queen"], f"In {LOC['museum']}, the Queen shows off the pea.",
            "Medium shot. The Queen stands proudly beside the glass box and points to the tiny pea with a grand "
            "sweep of her hand. [{c1}] She says: {q}", CASTLE, lead=1.0, retention=alone("queen", extra=NOBODY)),
    49: part([], f"In {LOC['museum']}, is it still there?",
             "Close shot of the glass box with the tiny green pea on its velvet cushion; the camera leans in very "
             "close, and the pea gives a tiny funny wobble.", "a cheeky boing, a giggle",
             retention=EMPTY + NOBODY),
    50: part(["leo", "mira"], f"Ending: {LOC['castle']} at sunset.",
             "Wide side view at sunset on the castle balcony. Prince Leo on the left and Princess Mira on the right "
             "stand side by side waving, the sky pink and gold behind the blue towers.",
             "birds, soft bells, a happy sigh", retention=keep("leo", "mira", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {CASTLE: "castle_bed", STORM: "storm_bed", NIGHT: "night_bed"})
SPOT = {}
SFX = {
    "castle_bed": (24.0, "field recording of a big quiet stone castle hall, soft echo, distant birds outside, calm "
                         "continuous ambience"),
    "storm_bed": (24.0, "field recording of heavy rain and wind at night, distant rolling thunder, continuous "
                        "ambience"),
    "night_bed": (24.0, "field recording of a quiet bedroom at night, soft crickets outside, calm continuous "
                        "ambience"),
}
MUSIC = {
    "castle": (42, "elegant fairy-tale children's music, harp, flute and strings, a castle on a hill, storybook, "
                   "instrumental, medium tempo"),
    "fussy": (88, "comic fussy children's music, harpsichord, pizzicato strings and bassoon, spoiled princesses "
                  "complaining, storybook comedy, instrumental, medium tempo"),
    "storm": (72, "dramatic but gentle children's music, timpani, strings and harp, a stormy night and a knock at "
                  "the gate, storybook, instrumental, medium tempo"),
    "pea": (72, "magical sneaky children's music, celesta, pizzicato strings and clarinet, a secret test with a "
                "pea, storybook, instrumental, medium tempo"),
    "night": (88, "comic restless children's music, bassoon, xylophone and soft strings, a princess who cannot "
                  "sleep, storybook comedy, instrumental, medium tempo"),
    "wedding": (92, "joyful royal wedding children's music, harp, trumpets, bells and strings, a happy ending, "
                    "storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"castle": 1, "fussy": 5, "storm": 15, "pea": 23, "night": 31, "wedding": 41}

POST = {
    "title": "The Princess and the Pea 👑🫛 | Full Bedtime Story for Kids | Kindness Matters Most",
    "hook": ("Prince Leo wants to marry a REAL princess. 👑 But the princesses who visit are fussy and rude to Toby "
             "the page boy… Then, on a stormy night, a soaking wet girl knocks at the gate. 🌧️ The Queen hides one "
             "tiny pea under twenty mattresses and twenty quilts! 🫛\n"
             "A long 3D animated Andersen fairy tale with read-along English subtitles and a kind twist: the prince "
             "chooses the princess with the kindest heart."),
    "lesson": "a kind heart matters more than a crown or a fancy title.",
    "ages": "3–8",
    "based_on": ('Based on Hans Christian Andersen\'s fairy tale "The Princess and the Pea" (public domain), retold '
                 "with original characters."),
    "chapters": {1: "A real princess?", 5: "Fussy princesses", 15: "The stormy night", 23: "The pea test",
                 31: "A terrible night", 41: "A kind heart", 47: "The famous pea"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องเจ้าหญิงกับเมล็ดถั่ว ข้อคิด: ความใจดีสำคัญกว่ามงกุฎหรือยศศักดิ์"),
    "hashtags": ["theprincessandthepea", "bedtimestory", "kidsstory", "fairytale", "kindness", "readalong"],
    "tags": ["the princess and the pea", "princess and the pea story", "andersen fairy tales for kids", "princess "
             "story for kids", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "เจ้าหญิงกับเมล็ดถั่ว"],
    "thumb": "Princess Mira peeking over the top of the twenty-mattress tower (scene 29), big text \"ONE TINY PEA?\"",
    "video": "the_princess_and_the_pea_tela.mp4",
}
