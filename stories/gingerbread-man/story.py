"""Kids Tales — The Gingerbread Man, LONG version (~6:48, 50 parts). American/English folk tale (public domain,
first printed 1875), original characters. Gentle for ages 2–6: the sly fox tries to trick him, but the Gingerbread Man
works it out, jumps off the fox's nose onto a floating log and is carried back to Granny and Grandpa, who say he is
family, not a snack. Scale: he is cookie-sized, so he is shown on tables, palms, tails and noses, or alone in his
own shots; never tiny in a wide shot with people. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "gbm"
TITLE = "The Gingerbread Man"
SUBTITLE = "a folk tale"
MORAL = "Remember: don't be too proud, think before you trust a stranger, and home is where you're loved!"
OUT_NAME = "the_gingerbread_man"
NOTE = ("Folk tale, original characters. The fox doesn't eat him: the Gingerbread Man jumps off the fox's nose onto a "
        "floating log and goes home to Granny and Grandpa.")
RISK = ["Cookie scale: the Gingerbread Man is always in his own shot or on a table, palm, tail or nose; the chasers "
        "are shown in their own shots.",
        "The chase line (25): five chasers in one row, side view, left to right; exact count.",
        "Riding the fox (35–39): side view in the water, the Gingerbread Man on the tail / back / nose."]

VOICES = {
    "GINGER": ("en-US-AnaNeural", "+0%", "+0Hz", "rubberband=pitch=1.08:formant=shifted"),        # cheeky cookie
    "GRANNY": ("en-GB-LibbyNeural", "-12%", "+0Hz", "rubberband=pitch=0.9:formant=preserved"),    # kind baker
    "GRANDPA": ("en-US-GuyNeural", "-16%", "+0Hz", "rubberband=pitch=0.88:formant=preserved"),    # kind old man
    "COW": ("en-US-AriaNeural", "-10%", "+0Hz", "rubberband=pitch=0.82:formant=preserved"),       # slow cow
    "HORSE": ("en-US-BrianNeural", "-8%", "+0Hz", "rubberband=pitch=0.9:formant=preserved"),      # horse
    "FARMER": ("en-GB-RyanNeural", "-8%", "+0Hz", "anull"),                                       # farmer
    "FOX": ("en-GB-ThomasNeural", "-12%", "+0Hz", "rubberband=pitch=0.94:formant=preserved"),     # sly, silky fox
}
COLOR = {"N": "&H0000D7FF", "GINGER": "&H003080E0", "GRANNY": "&H00C080F0", "GRANDPA": "&H00F0C080",
         "COW": "&H00F0F0F0", "HORSE": "&H0060A0D0", "FARMER": "&H0050C050", "FOX": "&H000060FF"}

LINES = [
    # act 1: baking
    (1, "N", "Once upon a time, in a little cottage by the woods, lived a kind old couple."),
    (2, "N", "One morning, Granny Rose decided to bake a special treat."),
    (3, "GRANNY", "I'll make a little gingerbread man, with a cherry smile!"),
    (4, "N", "She rolled the dough, cut out the shape, and gave him three sugar buttons."),
    (5, "N", "Then she popped him into the warm oven."),
    (6, "GRANDPA", "Mmm! Something smells delicious!"),
    (7, "N", "When the oven bell rang, Granny Rose opened the oven door..."),
    (8, "N", "...and out jumped the Gingerbread Man!"),
    (9, "GINGER", "Hello! I'm the Gingerbread Man, and I'm off to see the world!"),
    (10, "GRANNY", "Wait! Come back, little one!"),
    # act 2: the chase begins
    (11, "N", "But the Gingerbread Man ran out of the door, laughing all the way."),
    (12, "GINGER", "Run, run, as fast as you can! You can't catch me, I'm the Gingerbread Man!"),
    (13, "N", "Granny Rose and Grandpa Tom ran after him, but they could not catch him."),
    (14, "N", "Down the lane, he ran past a big brown cow."),
    (15, "COW", "Moo! Stop, little cookie! You look tasty!"),
    (16, "GINGER", "I ran from Granny and Grandpa, and I can run from you!"),
    (17, "N", "The cow ran after him, but she could not catch him."),
    (18, "N", "Over the hill, he ran past a horse eating hay."),
    (19, "HORSE", "Neigh! Stop! I'd like a nibble of you!"),
    (20, "GINGER", "Run, run, as fast as you can! You can't catch me, I'm the Gingerbread Man!"),
    # act 3: too proud
    (21, "N", "The horse galloped after him, but he could not catch him either."),
    (22, "N", "Next, he raced past a field where a farmer was digging potatoes."),
    (23, "FARMER", "Hey! Stop! You'd go nicely with my cup of tea!"),
    (24, "GINGER", "Ha ha! You're too slow! Nobody can catch me!"),
    (25, "N", "Now Granny, Grandpa, the cow, the horse and the farmer were all chasing him!"),
    (26, "N", "The Gingerbread Man ran and ran, feeling very proud of himself."),
    (27, "GINGER", "I'm the fastest in the whole wide world!"),
    (28, "N", "But then he came to a wide, rushing river, and he had to stop."),
    (29, "GINGER", "Oh no! I can't swim! I'll go all soggy!"),
    (30, "N", "Behind him, the chasers were getting closer and closer."),
    # act 4: the sly fox
    (31, "N", "Just then, a sly red fox stepped out from behind a tree."),
    (32, "FOX", "Hello, little biscuit. Do you need to cross the river?"),
    (33, "GINGER", "Yes, please! But I mustn't get wet!"),
    (34, "FOX", "Jump on my tail, and I'll swim you across."),
    (35, "N", "So the Gingerbread Man jumped onto the fox's bushy tail, and the fox began to swim."),
    (36, "FOX", "The water is getting deeper. Hop onto my back!"),
    (37, "N", "The Gingerbread Man hopped onto the fox's back."),
    (38, "FOX", "Deeper still! Quick, climb onto my nose!"),
    (39, "N", "He climbed onto the fox's nose, and the fox slowly opened his mouth..."),
    (40, "GINGER", "Wait a minute! You don't want to help me. You want to eat me!"),
    # act 5: the escape, and home
    (41, "N", "Quick as a wink, the Gingerbread Man jumped right off the fox's nose..."),
    (42, "N", "...and landed on a floating log, which bobbed him safely back to the riverbank."),
    (43, "FOX", "Oh, bother! That cookie was too clever for me!"),
    (44, "N", "On the bank, puffing and panting, were Granny Rose and Grandpa Tom."),
    (45, "GINGER", "Granny! Grandpa! I'm sorry I ran away. That fox nearly ate me!"),
    (46, "GRANNY", "Oh, little one! We were so worried about you!"),
    (47, "GRANDPA", "Nobody eats this gingerbread man. He's part of our family!"),
    (48, "N", "So everyone went back to the cottage, and Granny baked a big batch of cookies for all."),
    (49, "GINGER", "The world is big, but home is the best place of all!"),
    (50, "N", "And the Gingerbread Man lived happily with Granny and Grandpa, and never ran off with strangers again."),
]

BOARDS = {
    "ginger": ("the Gingerbread Man, a cartoon gingerbread cookie man with golden-brown baked skin, white icing "
               "squiggles on his wrists and ankles, two shiny raisin eyes, a red cherry smile and three pink sugar "
               "buttons down his tummy, standing on two legs with a cheeky grin."),
    "granny": ("Granny Rose, a kind round cartoon old woman with white hair in a bun, rosy cheeks, round glasses, a "
               "pink dress and a flowery white apron dusted with flour, standing with a warm smile."),
    "grandpa": ("Grandpa Tom, a kind skinny cartoon old man with a bald head, a big white moustache, a blue cardigan "
                "and brown trousers, standing with a cheerful smile."),
    "cow": ("a big brown-and-white cartoon cow with a pink nose, long eyelashes, little horns and a brass bell on a "
            "strap, standing on four legs, no clothes."),
    "horse": "a tall chestnut-brown cartoon horse with a blond mane and tail, standing on four legs, no clothes.",
    "farmer": ("Farmer Fred, a jolly cartoon farmer with a round tummy, a straw hat, a red neckerchief, blue denim "
               "dungarees and muddy boots, holding a spade, standing."),
    "fox": ("a sly slim cartoon red fox with a white chest, a long bushy tail with a white tip, narrow golden eyes "
            "and a sly smile, standing on four legs, no clothes."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "ginger": ("the Gingerbread Man, a cartoon gingerbread cookie man with raisin eyes, a red cherry smile, white "
               "icing squiggles and three pink sugar buttons"),
    "granny": "Granny Rose, a kind round cartoon old woman with white hair in a bun, round glasses and a flowery apron",
    "grandpa": "Grandpa Tom, a kind skinny cartoon old man with a big white moustache and a blue cardigan",
    "cow": "a big brown-and-white cartoon cow with a brass bell, no clothes",
    "horse": "a tall chestnut-brown cartoon horse with a blond mane, no clothes",
    "farmer": "Farmer Fred, a jolly cartoon farmer with a straw hat, a red neckerchief and blue denim dungarees",
    "fox": "a sly slim cartoon red fox with a white chest and a long bushy tail, no clothes",
}
SHORTD = {"ginger": "the Gingerbread Man", "granny": "Granny Rose in the flowery apron",
          "grandpa": "Grandpa Tom with the white moustache", "cow": "the brown-and-white cow",
          "horse": "the chestnut horse", "farmer": "Farmer Fred in the straw hat", "fox": "the red fox"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

COOKIE = " The Gingerbread Man is cookie-sized and fills a good part of the frame in a low close camera."
LOC = {
    "cottage": "a little thatched cottage with a red door and a flower garden at the edge of a green wood, sunny day",
    "kitchen": ("a cosy cottage kitchen with a big black iron oven, a wooden table dusted with flour, a rolling pin "
                "and copper pans on the wall"),
    "lane": "a winding country lane between hedges and wildflowers",
    "field": "a green hill with a haystack and a ploughed potato field",
    "river": "the grassy bank of a wide rushing blue river with reeds and a big tree",
    "water": "the middle of the wide blue river, gentle waves, reeds far away",
}
KITCHEN, COUNTRY, RIVER = "kitchen ambience", "country ambience", "river ambience"

PARTS = {
    # ---------------- act 1: baking ----------------
    1: part([], f"Opening: {LOC['cottage']}.",
            "Wide establishing shot, slow push-in towards the little thatched cottage with a red door at the edge of "
            "the green wood, smoke curling from the chimney, flowers nodding in the garden.",
            "birds, a gentle breeze, a distant cuckoo", retention=EMPTY + NOBODY),
    2: part(["granny"], f"In {LOC['kitchen']}, Granny Rose ties her apron.",
            "Medium shot. Granny Rose ties her flowery apron, rolls up her sleeves and smiles, reaching for a big "
            "mixing bowl on the floury table.", "a happy hum, clinking bowls", retention=alone("granny", extra=NOBODY)),
    3: say(3, ["granny"], f"In {LOC['kitchen']}, Granny Rose plans her treat.",
           "Medium close-up. Granny Rose stirs golden dough in the bowl with a wooden spoon and winks. [{c1}] She "
           "says: {q}", KITCHEN, lead=1.0, retention=alone("granny", extra=NOBODY)),
    4: part(["granny"], f"In {LOC['kitchen']}, Granny shapes the dough.",
            "Close shot of the floury table. Granny Rose's hands roll out golden dough with a rolling pin, cut out a "
            "little man shape and press three pink sugar buttons down his tummy.", "a rolling pin, soft taps",
            retention=alone("granny", extra=" Only her hands are seen." + NOBODY)),
    5: part(["granny"], f"In {LOC['kitchen']}, into the oven.",
            "Medium side view. Granny Rose slides a baking tray into the big black iron oven and closes the door "
            "with a clang, then dusts off her hands.", "an oven door clang, a crackling fire",
            retention=alone("granny", extra=NOBODY)),
    6: say(6, ["grandpa"], f"In {LOC['kitchen']}, Grandpa smells the baking.",
           "Medium shot. Grandpa Tom pokes his head in through the kitchen doorway, sniffs the air with his eyes "
           "closed and smiles under his big white moustache. [{c1}] He says: {q}", KITCHEN, lead=1.0,
           retention=alone("grandpa", extra=NOBODY)),
    7: part(["granny"], f"In {LOC['kitchen']}, the oven bell rings.",
            "Medium side view. A little brass bell on the oven rings; Granny Rose puts on oven gloves and pulls the "
            "oven door open, warm light pouring out.", "a ding-ding bell, an oven door creak",
            retention=alone("granny", extra=NOBODY)),
    8: part(["ginger"], f"In {LOC['kitchen']}, the Gingerbread Man jumps out.",
            "Low close shot at the oven door. The Gingerbread Man sits up on the hot baking tray, blinks his raisin "
            "eyes, then springs out and lands on the floury table with a puff of flour." + COOKIE,
            "a boing, a puff of flour, a gasp", retention=alone("ginger", extra=NOBODY)),
    9: say(9, ["ginger"], f"In {LOC['kitchen']}, the Gingerbread Man says hello.",
           "Low close shot on the floury table. The Gingerbread Man bows, then waves both arms with a big cherry "
           "grin." + COOKIE + " [{c1}] He says: {q}", KITCHEN, lead=0.8, retention=alone("ginger", extra=NOBODY)),
    10: say(10, ["granny"], f"In {LOC['kitchen']}, Granny calls after him.",
            "Medium shot. Granny Rose drops her oven gloves and reaches out with both hands, eyes wide. [{c1}] She "
            "cries: {q}", KITCHEN, lead=0.8, retention=alone("granny", extra=NOBODY)),
    # ---------------- act 2: the chase begins ----------------
    11: part(["ginger"], f"At {LOC['cottage']}, he runs out of the door.",
             "Low side view in the garden. The Gingerbread Man runs from left to right out of the red cottage door "
             "and down the garden path, laughing, his little legs a blur." + COOKIE,
             "tiny running steps, laughter, birds", retention=alone("ginger", extra=NOBODY)),
    12: say(12, ["ginger"], f"On {LOC['lane']}, the famous rhyme.",
            "Low close tracking shot. The Gingerbread Man runs along the lane, turns his head back and sings "
            "cheekily, waving one arm." + COOKIE + " [{c1}] He sings: {q}", COUNTRY, lead=0.6,
            retention=alone("ginger", extra=NOBODY)),
    13: part(["granny", "grandpa"], f"On {LOC['lane']}, Granny and Grandpa run.",
             "Medium wide side view. Granny Rose and Grandpa Tom run from left to right along the lane, puffing, "
             "Granny holding up her apron and Grandpa holding his back.", "puffing, running footsteps",
             retention=keep("granny", "grandpa", extra=NOBODY)),
    14: part(["cow"], f"On {LOC['lane']}, the big brown cow.",
             "Medium shot. The big brown-and-white cow stands by the hedge chewing grass, then lifts her head as "
             "something small whizzes past, her bell clanking.", "chewing, a cow bell, a whoosh",
             retention=alone("cow", extra=NOBODY)),
    15: say(15, ["cow"], f"On {LOC['lane']}, the cow wants a taste.",
            "Medium close-up. The cow licks her lips with a long pink tongue and looks down hungrily. [{c1}] She "
            "moos: {q}", COUNTRY, lead=1.0, retention=alone("cow", extra=NOBODY)),
    16: say(16, ["ginger"], f"On {LOC['lane']}, the Gingerbread Man teases the cow.",
            "Low close shot. The Gingerbread Man runs backwards, wiggling his fingers at his ears and laughing." +
            COOKIE + " [{c1}] He laughs: {q}", COUNTRY, lead=0.8, retention=alone("ginger", extra=NOBODY)),
    17: part(["cow"], f"On {LOC['lane']}, the cow runs.",
             "Medium wide side view. The cow lumbers from left to right along the lane after him, her bell clanking "
             "and her udder swinging, puffing hard.", "heavy hooves, a clanking bell, moo",
             retention=alone("cow", extra=NOBODY)),
    18: part(["horse"], f"On {LOC['field']}, the horse eats hay.",
             "Medium shot. The chestnut horse munches hay from a haystack on the green hill, then turns his head "
             "and flicks his ears in surprise.", "munching, a snort, wind", retention=alone("horse", extra=NOBODY)),
    19: say(19, ["horse"], f"On {LOC['field']}, the horse wants a nibble.",
            "Medium close-up. The horse shows his big teeth in a hungry grin, hay sticking out of his mouth. [{c1}] "
            "He neighs: {q}", COUNTRY, lead=1.0, retention=alone("horse", extra=NOBODY)),
    20: say(20, ["ginger"], f"On {LOC['field']}, the rhyme again.",
            "Low close tracking shot. The Gingerbread Man runs over the hill, jumps over a tuft of grass and sings "
            "with a cheeky grin." + COOKIE + " [{c1}] He sings: {q}", COUNTRY, lead=0.6,
            retention=alone("ginger", extra=NOBODY)),
    # ---------------- act 3: too proud ----------------
    21: part(["horse"], f"On {LOC['field']}, the horse gallops.",
             "Wide side view. The chestnut horse gallops from left to right over the green hill, his blond mane "
             "flying.", "galloping hooves, a whinny", retention=alone("horse", extra=NOBODY)),
    22: part(["farmer"], f"On {LOC['field']}, Farmer Fred digs potatoes.",
             "Medium shot. Farmer Fred digs potatoes with his spade, a cup of tea steaming on a fence post beside "
             "him, then looks up and pushes back his straw hat.", "digging, birdsong",
             retention=alone("farmer", extra=NOBODY)),
    23: say(23, ["farmer"], f"On {LOC['field']}, the farmer shouts.",
            "Medium close-up. Farmer Fred points his spade and grins, lifting his cup of tea in the other hand. "
            "[{c1}] He shouts: {q}", COUNTRY, lead=1.0, retention=alone("farmer", extra=NOBODY)),
    24: say(24, ["ginger"], f"On {LOC['field']}, the Gingerbread Man boasts.",
            "Low close shot. The Gingerbread Man stops on a potato, puts his hands on his hips and laughs, then "
            "zooms off." + COOKIE + " [{c1}] He laughs: {q}", COUNTRY, lead=0.8,
            retention=alone("ginger", extra=NOBODY)),
    25: part(["granny", "grandpa", "cow", "horse", "farmer"], f"On {LOC['lane']}, the long line of chasers.",
             "Wide side view. From left to right in one line, running from left to right: Granny Rose, Grandpa Tom, "
             "the brown-and-white cow, the chestnut horse and Farmer Fred with his spade, all puffing.",
             "a stampede of feet and hooves, puffing, moo, neigh",
             retention=keep("granny", "grandpa", "cow", "horse", "farmer", extra=NOBODY)),
    26: part(["ginger"], f"On {LOC['lane']}, the Gingerbread Man feels proud.",
             "Low close tracking shot. The Gingerbread Man runs with his chin up and his chest puffed out, waving at "
             "the butterflies like a champion." + COOKIE, "tiny running steps, a proud hum",
             retention=alone("ginger", extra=" Only two butterflies fly past." + NOBODY)),
    27: say(27, ["ginger"], f"On {LOC['lane']}, the fastest in the world.",
            "Low close shot. The Gingerbread Man jumps onto a big stone and raises both arms like a winner." + COOKIE +
            " [{c1}] He shouts: {q}", COUNTRY, lead=0.8, retention=alone("ginger", extra=NOBODY)),
    28: part([], f"At {LOC['river']}, the wide river.",
             "Wide shot of the wide rushing blue river, reeds swaying at the edge, the far bank a long way away.",
             "rushing water, wind in the reeds", retention=EMPTY + NOBODY),
    29: say(29, ["ginger"], f"At {LOC['river']}, he can't swim.",
            "Low close shot at the water's edge. The Gingerbread Man skids to a stop, wobbles at the edge and "
            "clutches his head in panic." + COOKIE + " [{c1}] He cries: {q}", RIVER, lead=0.8,
            retention=alone("ginger", extra=NOBODY)),
    30: part([], f"On {LOC['lane']}, the chasers are coming.",
             "Wide shot down the lane: a cloud of dust rises over the hedges, getting closer and closer.",
             "distant stampede, moo, neigh, shouts", retention=EMPTY + " Only the dust cloud moves." + NOBODY),
    # ---------------- act 4: the sly fox ----------------
    31: part(["fox"], f"At {LOC['river']}, the sly fox appears.",
             "Medium side view. The sly red fox steps out from behind the big tree from left to right, his bushy "
             "tail swishing, and smiles a slow, sly smile.", "soft paws, a sly hum",
             retention=alone("fox", extra=NOBODY)),
    32: say(32, ["fox", "ginger"], f"At {LOC['river']}, the fox offers help.",
            "Low side two-shot at the water's edge. The fox on the left lies down low, so his face is close to the "
            "Gingerbread Man standing on the right on a stone." + COOKIE + " [{c1}] The fox purrs: {q}", RIVER,
            lead=1.0, retention=keep("fox", "ginger", extra=NOBODY)),
    33: say(33, ["ginger", "fox"], f"At {LOC['river']}, the Gingerbread Man says yes.",
            "Low side two-shot. The Gingerbread Man on the left nods eagerly and looks back over his shoulder; the "
            "fox on the right smiles sweetly." + COOKIE + " [{c1}] He says: {q}", RIVER, lead=0.8,
            retention=keep("ginger", "fox", extra=NOBODY)),
    34: say(34, ["fox"], f"At {LOC['river']}, jump on my tail.",
            "Medium shot. The fox steps into the shallow water and swishes his long bushy tail towards the bank "
            "with a sly wink. [{c1}] He says: {q}", RIVER, lead=1.0, retention=alone("fox", extra=NOBODY)),
    35: part(["fox", "ginger"], f"In {LOC['water']}, riding on the tail.",
             "Medium side view in the water. The fox swims from left to right, only his head and back above the "
             "water; the Gingerbread Man sits on the end of his bushy tail, holding on tight.",
             "splashing, paddling", retention=keep("fox", "ginger", extra=NOBODY)),
    36: say(36, ["fox"], f"In {LOC['water']}, hop onto my back.",
            "Close side view. The fox swims, turning his head back with a sweet sly smile. [{c1}] He says: {q}",
            RIVER, lead=1.0, retention=alone("fox", extra=NOBODY)),
    37: part(["fox", "ginger"], f"In {LOC['water']}, onto the fox's back.",
             "Medium side view in the water. The Gingerbread Man hops from the fox's tail up onto the middle of his "
             "back and sits there, holding the red fur.", "splashing, a little hop",
             retention=keep("fox", "ginger", extra=NOBODY)),
    38: say(38, ["fox"], f"In {LOC['water']}, climb onto my nose.",
            "Close side view. The fox lifts his nose high out of the water and smiles. [{c1}] He says quickly: {q}",
            RIVER, lead=1.0, retention=alone("fox", extra=NOBODY)),
    39: part(["fox", "ginger"], f"In {LOC['water']}, on the fox's nose.",
             "Close side view. The Gingerbread Man stands on the tip of the fox's black nose; the fox's eyes slide "
             "up towards him and his mouth slowly opens, showing his teeth.", "a slow creak, tense music",
             retention=keep("fox", "ginger", extra=NOBODY)),
    40: say(40, ["ginger"], f"In {LOC['water']}, the Gingerbread Man works it out.",
            "Close-up. The Gingerbread Man looks down at the opening mouth, his raisin eyes go wide, and he points "
            "at the fox." + COOKIE + " [{c1}] He shouts: {q}", RIVER, lead=0.8,
            retention=alone("ginger", extra=NOBODY)),
    # ---------------- act 5: the escape, and home ----------------
    41: part(["fox", "ginger"], f"In {LOC['water']}, he jumps off the fox's nose.",
             "Medium side view. The Gingerbread Man springs high off the fox's nose to the right, and the fox's "
             "jaws snap shut on nothing but air.", "a boing, a snap, a surprised yelp",
             retention=keep("fox", "ginger", extra=NOBODY)),
    42: part(["ginger"], f"In {LOC['water']}, the floating log.",
             "Medium wide shot. The Gingerbread Man lands on a floating log and rides it like a little boat, "
             "bobbing towards the grassy bank, laughing with relief." + COOKIE, "a plop, gentle waves, laughter",
             retention=alone("ginger", extra=NOBODY)),
    43: say(43, ["fox"], f"In {LOC['water']}, the fox gives up.",
            "Medium shot. The wet fox treads water, his ears drooping, and slaps the water with one paw. [{c1}] He "
            "grumbles: {q}", RIVER, lead=1.0, retention=alone("fox", extra=NOBODY)),
    44: part(["granny", "grandpa"], f"At {LOC['river']}, Granny and Grandpa arrive.",
             "Medium side two-shot on the bank. Granny Rose on the left and Grandpa Tom on the right arrive, "
             "puffing and panting, hands on their knees, then look up and gasp.", "puffing, a gasp",
             retention=keep("granny", "grandpa", extra=NOBODY)),
    45: say(45, ["ginger"], f"At {LOC['river']}, the Gingerbread Man says sorry.",
            "Low close shot on the bank. The Gingerbread Man jumps off the log, runs up the grass and holds out his "
            "arms, his cherry smile wobbling." + COOKIE + " [{c1}] He cries: {q}", RIVER, lead=0.6,
            retention=alone("ginger", extra=NOBODY)),
    46: say(46, ["granny", "ginger"], f"At {LOC['river']}, Granny holds him.",
            "Medium close-up. Granny Rose holds the Gingerbread Man on her open palm towards the camera and smiles "
            "with happy tears behind her round glasses. [{c1}] She says: {q}", RIVER, lead=1.0,
            retention=keep("granny", "ginger", extra=NOBODY)),
    47: say(47, ["grandpa"], f"At {LOC['river']}, Grandpa protects him.",
            "Medium shot. Grandpa Tom turns to face the chasers off screen, holds up one hand like a policeman and "
            "puffs out his chest. [{c1}] He says firmly: {q}", RIVER, lead=1.0,
            retention=alone("grandpa", extra=NOBODY)),
    48: part(["granny"], f"In {LOC['kitchen']}, a big batch of cookies.",
             "Medium shot. Granny Rose pulls a big tray of golden round cookies out of the oven, steam rising, and "
             "smiles.", "an oven door, a happy hum", retention=alone("granny", extra=NOBODY)),
    49: say(49, ["ginger"], f"In {LOC['kitchen']}, home is best.",
            "Low close shot on the kitchen table, next to a plate of round cookies. The Gingerbread Man sits on a "
            "teacup saucer and smiles warmly." + COOKIE + " [{c1}] He says: {q}", KITCHEN, lead=1.0,
            retention=alone("ginger", extra=NOBODY)),
    50: part(["granny", "grandpa", "ginger"], f"Ending: evening in {LOC['kitchen']}.",
             "Medium side view by the warm oven in the evening. Granny Rose on the left and Grandpa Tom on the right "
             "sit at the table smiling; the Gingerbread Man sits between them on the table, waving goodnight.",
             "a crackling fire, a ticking clock, soft laughter",
             retention=keep("granny", "grandpa", "ginger", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {KITCHEN: "kitchen_bed", COUNTRY: "country_bed", RIVER: "river_bed"})
SPOT = {}
SFX = {
    "kitchen_bed": (24.0, "field recording of a cosy cottage kitchen, a gently crackling oven fire, a ticking clock, "
                          "calm continuous ambience"),
    "country_bed": (24.0, "field recording of a sunny countryside lane, birdsong, a gentle breeze, calm continuous "
                          "ambience"),
    "river_bed": (24.0, "field recording of a wide river bank, flowing water, reeds in the wind, calm continuous "
                        "ambience"),
}
MUSIC = {
    "bake": (92, "warm cosy children's music, glockenspiel, pizzicato strings and clarinet, baking in a cottage "
                 "kitchen, storybook, instrumental, medium tempo"),
    "chase": (88, "fast cheeky chase children's music, fiddle, xylophone, tuba and snare, a cookie running away, "
                  "storybook comedy, instrumental, fast tempo"),
    "proud": (64, "bouncy proud children's music, trumpet, xylophone and pizzicato strings, a show-off running "
                  "faster and faster, storybook comedy, instrumental, fast tempo"),
    "river": (64, "sly sneaky children's music, bassoon, clarinet and soft pizzicato, a tricky fox by a river, "
                  "storybook, instrumental, medium tempo"),
    "trick": (56, "tense gentle children's music, low strings, harp and timpani, crossing a river on a fox, "
                  "storybook suspense, instrumental, medium tempo"),
    "escape": (40, "triumphant comic children's music, brass, xylophone and strings, a clever escape, storybook, "
                   "instrumental, fast tempo"),
    "home": (61, "warm happy ending children's music, glockenspiel, acoustic guitar and strings, home with family, "
                 "storybook, instrumental, slow tempo"),
}
MUSIC_AT = {"bake": 1, "chase": 11, "proud": 21, "river": 28, "trick": 35, "escape": 41, "home": 45}

POST = {
    "title": "The Gingerbread Man 🍪🦊 | Full Bedtime Story for Kids | Run, Run, as Fast as You Can!",
    "hook": ("\"Run, run, as fast as you can! You can't catch me, I'm the Gingerbread Man!\" 🍪 He jumps out of "
             "Granny's oven and runs away from everyone: a cow, a horse, a farmer… until he reaches a wide river and "
             "meets a sly red fox. 🦊\n"
             "A long 3D animated folk tale with read-along English subtitles and a clever, gentle ending: the "
             "Gingerbread Man escapes the fox and comes home to Granny and Grandpa."),
    "lesson": "don't be too proud, think before you trust a stranger, and home is where you're loved.",
    "ages": "2–6",
    "based_on": ('Based on the folk tale "The Gingerbread Man" (public domain), retold with original characters and '
                 "a gentle ending."),
    "chapters": {1: "Baking day", 11: "Run, run!", 21: "Nobody can catch me", 28: "The river",
                 31: "The sly fox", 41: "The clever escape", 44: "Home"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องเจ้าขนมปังขิง ข้อคิด: อย่าหยิ่งผยอง คิดก่อนเชื่อคนแปลกหน้า และบ้านคือที่ที่มีคนรักเรา"),
    "hashtags": ["thegingerbreadman", "bedtimestory", "kidsstory", "fairytale", "strangerdanger", "readalong"],
    "tags": ["the gingerbread man", "gingerbread man story", "run run as fast as you can", "fairy tales for kids",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ขนมปังขิง"],
    "thumb": "the Gingerbread Man on the fox's nose over the river (scene 39), big text \"RUN, RUN!\"",
    "video": "the_gingerbread_man_tela.mp4",
}
