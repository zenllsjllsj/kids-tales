"""Kids Tales — The Boy Who Cried Wolf, LONG version (~6:48, 50 parts). Aesop (public domain), original characters.
Gentle for ages 3–8: the wolf is a skinny, comic wolf who only chases the sheep into the forest; nobody is eaten.
Sam says sorry, the grown-ups help him anyway, every sheep is found, and Sam keeps his promise to tell the truth.
Storyboard: storyboard.md (python storyboard_md.py boy-cried-wolf)."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "bcw"
TITLE = "The Boy Who Cried Wolf"
SUBTITLE = "a fable by Aesop"
MORAL = "Remember: always tell the truth, so people will believe you when it really matters!"
OUT_NAME = "the_boy_who_cried_wolf"
NOTE = ("Aesop, original characters. The wolf only chases the sheep into the forest; Sam says sorry, everyone helps "
        "him search, and every sheep comes home.")
RISK = ["Flock shots (6, 37, 46, 48): sheep only, no extra people; Woolly is the only lamb with a blue bell.",
        "Running grown-ups (13, 23, 45): three or four in one line, side view, left to right.",
        "Wolf + Sam (38): side view, Sam on the left, wolf on the right, wolf jumps back."]

VOICES = {
    "SAM": ("en-US-EricNeural", "-6%", "+0Hz", "rubberband=pitch=1.3:formant=shifted"),            # 9-year-old boy
    "GRANDPA": ("en-US-GuyNeural", "-18%", "+0Hz", "rubberband=pitch=0.88:formant=preserved"),    # kind old man
    "MRSPLUM": ("en-US-EmmaNeural", "-6%", "+0Hz", "anull"),                                      # farmer woman
    "MROAK": ("en-US-ChristopherNeural", "-10%", "+0Hz", "rubberband=pitch=0.92:formant=preserved"),  # woodcutter
}
COLOR = {"N": "&H0000D7FF", "SAM": "&H004060E0", "GRANDPA": "&H00F0C080", "MRSPLUM": "&H0040D0F0",
         "MROAK": "&H0050B050"}

LINES = [
    # act 1: a bored shepherd
    (1, "N", "Once upon a time, at the foot of a green hill, there was a little village."),
    (2, "N", "In the village lived a boy named Sam, who had a very important job."),
    (3, "N", "Sam looked after the village sheep, and the smallest lamb, Woolly, followed him everywhere."),
    (4, "GRANDPA", "Remember, Sam. If a wolf comes, shout, and we'll all come running."),
    (5, "SAM", "I will, Grandpa! Come on, Woolly!"),
    (6, "N", "Up on the hill, the sheep munched grass, and munched grass, and munched more grass."),
    (7, "SAM", "Sheep, sheep, sheep. Nothing ever happens up here!"),
    (8, "N", "Sam counted the clouds. He counted the sheep. He even counted his own toes."),
    (9, "N", "Then a naughty idea popped into his head."),
    (10, "SAM", "I know! I'll play a trick on everyone!"),
    # act 2: the first trick
    (11, "SAM", "Wolf! Wolf! A wolf is chasing the sheep!"),
    (12, "N", "Down in the village, Mrs. Plum dropped her apples, and Mr. Oak dropped his logs."),
    (13, "N", "Grandpa Ned, Mrs. Plum and Mr. Oak ran up the hill as fast as they could!"),
    (14, "MRSPLUM", "Where is it? Where's the wolf?"),
    (15, "SAM", "There's no wolf! Ha ha! I fooled you!"),
    (16, "N", "Everyone was hot, tired, and very, very cross."),
    (17, "MROAK", "That wasn't funny, Sam. Not funny at all!"),
    (18, "GRANDPA", "Never cry wolf when there is no wolf, Sam."),
    (19, "N", "They walked back down the hill, grumbling all the way."),
    (20, "N", "But Sam just giggled, and little Woolly tilted her head."),
    # act 3: the second trick
    (21, "N", "The very next day, Sam was bored again."),
    (22, "SAM", "Wolf! Wolf! Help! The wolf is here!"),
    (23, "N", "Once again, everyone dropped everything and ran up the hill."),
    (24, "N", "Mrs. Plum even ran with a frying pan in her hand!"),
    (25, "SAM", "Ha ha! Fooled you again!"),
    (26, "MRSPLUM", "Sam! You naughty boy! We won't believe you again!"),
    (27, "N", "Grandpa Ned shook his head sadly, and they all went home."),
    (28, "N", "That evening, Woolly would not even look at Sam."),
    (29, "SAM", "What's wrong, Woolly? It was only a joke."),
    (30, "N", "But at the edge of the dark forest, two yellow eyes were watching..."),
    # act 4: the real wolf
    (31, "N", "The next morning, a skinny grey wolf crept out of the trees."),
    (32, "N", "He licked his lips and looked at the fat, fluffy sheep."),
    (33, "SAM", "Wolf! A real wolf! Help! Wolf!"),
    (34, "N", "Down in the village, everyone heard him."),
    (35, "MROAK", "Not again! We won't be fooled this time."),
    (36, "N", "Nobody came. Not one single person."),
    (37, "N", "The wolf leapt forward, and the sheep ran away in every direction!"),
    (38, "SAM", "Shoo! Go away! Leave them alone!"),
    (39, "N", "The wolf chased the sheep deep into the forest, and Sam was all alone."),
    (40, "N", "Sam sat down on the empty hill and began to cry."),
    # act 5: sorry, and the search
    (41, "N", "Then he ran all the way down to the village."),
    (42, "SAM", "I'm sorry I lied! But this time it's true! Please help me!"),
    (43, "GRANDPA", "Nobody believes a fibber, Sam, even when he tells the truth."),
    (44, "GRANDPA", "But you said sorry. Come on, everyone, let's find those sheep!"),
    (45, "N", "They searched behind bushes, under trees, and inside hollow logs."),
    (46, "N", "One by one, the sheep came out, safe and sound. The wolf had run far away."),
    (47, "SAM", "Woolly! There you are!"),
    (48, "N", "Back on the hill, Sam counted every single sheep. They were all home."),
    (49, "SAM", "From now on, I'll always tell the truth. I promise!"),
    (50, "N", "And from that day on, Sam always told the truth, and everyone trusted him again."),
]

BOARDS = {
    "sam": ("Sam, a 9-year-old cartoon shepherd boy with messy light-brown hair, a red woolly cap, a green tunic with "
            "a brown belt, brown shorts and sandals, holding a curved wooden shepherd's crook, standing with a cheeky "
            "grin."),
    "woolly": ("Woolly, a tiny fluffy white cartoon lamb with big shiny eyes and a little blue bell on a blue ribbon "
               "around her neck, standing on four legs, no clothes."),
    "grandpa": ("Grandpa Ned, a kind old cartoon man with a fluffy white beard, round glasses, a brown waistcoat over "
                "a cream shirt and a wooden walking stick, standing with a gentle smile."),
    "mrsplum": ("Mrs. Plum, a round cheerful cartoon farmer woman with rosy cheeks, a yellow headscarf, a purple dress "
                "and a white apron, standing with her hands on her hips."),
    "mroak": ("Mr. Oak, a tall strong cartoon woodcutter with a bushy red beard, a red-and-black checked shirt, brown "
              "trousers and big boots, standing."),
    "wolf": ("a skinny grey cartoon wolf with a long nose, big pointy ears, a bushy tail and a sly, silly grin, "
             "standing on four legs, no clothes."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "sam": "Sam, a 9-year-old cartoon shepherd boy with messy light-brown hair, a red woolly cap and a green tunic",
    "woolly": "Woolly, a tiny fluffy white cartoon lamb with a little blue bell on a blue ribbon, no clothes",
    "grandpa": "Grandpa Ned, a kind old cartoon man with a fluffy white beard, round glasses and a brown waistcoat",
    "mrsplum": "Mrs. Plum, a round cartoon farmer woman with a yellow headscarf, a purple dress and a white apron",
    "mroak": "Mr. Oak, a tall cartoon woodcutter with a bushy red beard and a red-and-black checked shirt",
    "wolf": "a skinny grey cartoon wolf with a long nose, big pointy ears and a bushy tail, no clothes",
}
SHORTD = {"sam": "Sam, the boy in the red woolly cap", "woolly": "Woolly, the tiny lamb with the blue bell",
          "grandpa": "Grandpa Ned with the white beard", "mrsplum": "Mrs. Plum in the yellow headscarf",
          "mroak": "Mr. Oak with the red beard", "wolf": "the skinny grey wolf"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

FLOCK = (" The only animals are fluffy white sheep; only Woolly wears a blue bell. Nobody else is in the shot.")
LOC = {
    "village": ("a little village of thatched cottages with a stone well in the middle, at the foot of a green hill, "
                "sunny morning"),
    "hill": "a wide grassy hilltop with a lone apple tree and a low stone wall, the little village far below",
    "path": "a winding dirt path climbing from the village up the green hill",
    "forest": "the edge of a dark pine forest beside the green hill",
}
HILL, VILLAGE, FOREST = "hill ambience", "village ambience", "forest ambience"

PARTS = {
    # ---------------- act 1: a bored shepherd ----------------
    1: part([], f"Opening: {LOC['village']}.",
            "Wide establishing shot, slow push-in over the little village of thatched cottages at the foot of a green "
            "hill, smoke curling from the chimneys, a flock of white sheep dotted on the hillside above.",
            "birds, distant sheep bleating, a cockerel", retention=EMPTY),
    2: part(["sam"], f"In {LOC['village']}, Sam.",
            "Medium shot by the stone well. Sam stands tall, proudly holding his wooden shepherd's crook, and pushes "
            "his red woolly cap up with a cheeky grin.", "birds, a gentle breeze", retention=alone("sam", extra=NOBODY)),
    3: part(["sam", "woolly"], f"In {LOC['village']}, Sam and Woolly.",
            "Medium side view. Sam walks from left to right with his crook, and tiny Woolly the lamb trots right "
            "behind him, her little blue bell jingling.", "footsteps, a tiny bell, a soft baa",
            retention=keep("sam", "woolly", extra=NOBODY)),
    4: say(4, ["grandpa", "sam"], f"In {LOC['village']}, Grandpa Ned gives Sam a warning.",
           "Medium side two-shot by the well. Grandpa Ned on the left leans on his walking stick and wags a finger "
           "kindly; Sam on the right nods. [{c1}] Grandpa says: {q}", VILLAGE, lead=1.0,
           retention=keep("grandpa", "sam", extra=NOBODY)),
    5: say(5, ["sam", "woolly"], f"On {LOC['path']}, Sam sets off with Woolly.",
           "Medium side view. Sam waves back over his shoulder and starts up the dirt path, Woolly the lamb hopping "
           "after him. [{c1}] Sam calls: {q}", HILL, lead=1.0, retention=keep("sam", "woolly", extra=NOBODY)),
    6: part([], f"On {LOC['hill']}, the sheep munch grass.",
            "Wide shot of the grassy hilltop: a flock of fluffy white sheep munch the grass slowly, tails twitching, "
            "under the lone apple tree.", "munching, soft bleats, a breeze", retention=EMPTY + FLOCK),
    7: say(7, ["sam"], f"On {LOC['hill']}, Sam is bored.",
           "Medium shot. Sam lies on his back in the grass under the apple tree, his crook beside him, and throws his "
           "arms out with a big bored sigh. [{c1}] He groans: {q}", HILL, lead=1.0,
           retention=alone("sam", extra=NOBODY)),
    8: part(["sam"], f"On {LOC['hill']}, Sam counts his toes.",
            "Medium shot. Sam sits in the grass, takes off one sandal and wiggles his toes, counting them one by one "
            "on his fingers with a silly frown.", "a breeze, a bored hum", retention=alone("sam", extra=NOBODY)),
    9: part(["sam"], f"On {LOC['hill']}, a naughty idea.",
            "Close-up. Sam's eyes slowly go wide, then narrow; a cheeky, mischievous grin spreads across his face and "
            "he rubs his hands together.", "a sly little musical sting", retention=alone("sam", extra=NOBODY)),
    10: say(10, ["sam"], f"On {LOC['hill']}, Sam plans a trick.",
            "Medium close-up. Sam jumps to his feet, snaps his fingers and grins. [{c1}] He whispers: {q}", HILL,
            lead=1.0, retention=alone("sam", extra=NOBODY)),
    # ---------------- act 2: the first trick ----------------
    11: say(11, ["sam"], f"On {LOC['hill']}, Sam shouts wolf.",
            "Medium shot at the edge of the hilltop. Sam cups both hands around his mouth and shouts down towards the "
            "village far below, pretending to be scared. [{c1}] He shouts: {q}", HILL, lead=0.8,
            retention=alone("sam", extra=NOBODY)),
    12: part(["mrsplum", "mroak"], f"In {LOC['village']}, everyone drops what they are holding.",
             "Medium side two-shot by the well. Mrs. Plum on the left drops her basket and red apples bounce "
             "everywhere; Mr. Oak on the right drops an armful of logs with a clatter; both look up at the hill.",
             "apples bouncing, logs clattering, gasps", retention=keep("mrsplum", "mroak", extra=NOBODY)),
    13: part(["grandpa", "mrsplum", "mroak"], f"On {LOC['path']}, everyone runs up the hill.",
             "Wide side view. From left to right, Grandpa Ned with his walking stick, Mrs. Plum and Mr. Oak run up "
             "the winding dirt path from left to right as fast as they can, puffing.",
             "running footsteps, puffing, a breeze",
             retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    14: say(14, ["mrsplum"], f"On {LOC['hill']}, Mrs. Plum looks for the wolf.",
            "Medium shot. Mrs. Plum, red-faced and puffing, holds her yellow headscarf and looks left and right. "
            "[{c1}] She gasps: {q}", HILL, lead=0.8, retention=alone("mrsplum", extra=NOBODY)),
    15: say(15, ["sam"], f"On {LOC['hill']}, Sam laughs at his trick.",
            "Medium shot. Sam rolls about in the grass, holding his tummy and laughing, kicking his legs in the "
            "air. [{c1}] He laughs: {q}", HILL, lead=1.0, retention=alone("sam", extra=NOBODY)),
    16: part(["grandpa", "mrsplum", "mroak"], f"On {LOC['hill']}, everyone is cross.",
             "Medium wide side view. From left to right, Grandpa Ned, Mrs. Plum and Mr. Oak stand in a row, puffing "
             "and wiping their brows, then cross their arms and frown.", "heavy puffing, a cross harrumph",
             retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    17: say(17, ["mroak"], f"On {LOC['hill']}, Mr. Oak is cross.",
            "Medium close-up. Mr. Oak scowls under his bushy red beard and points a big finger. [{c1}] He says "
            "crossly: {q}", HILL, lead=1.0, retention=alone("mroak", extra=NOBODY)),
    18: say(18, ["grandpa", "sam"], f"On {LOC['hill']}, Grandpa warns Sam.",
            "Medium side two-shot. Grandpa Ned on the left leans on his stick and looks at Sam over his round "
            "glasses; Sam on the right shrugs with a cheeky grin. [{c1}] Grandpa says gravely: {q}", HILL, lead=1.0,
            retention=keep("grandpa", "sam", extra=NOBODY)),
    19: part(["grandpa", "mrsplum", "mroak"], f"On {LOC['path']}, everyone walks home grumbling.",
             "Wide side view. From left to right, Grandpa Ned, Mrs. Plum and Mr. Oak trudge down the dirt path from "
             "left to right towards the village, shaking their heads.", "slow footsteps, grumbling",
             retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    20: part(["sam", "woolly"], f"On {LOC['hill']}, Sam giggles and Woolly tilts her head.",
             "Medium side two-shot. Sam on the left giggles into his hand; tiny Woolly the lamb on the right tilts "
             "her head and looks at him, puzzled, her blue bell tinkling.", "a giggle, a tiny bell, a soft baa",
             retention=keep("sam", "woolly", extra=NOBODY)),
    # ---------------- act 3: the second trick ----------------
    21: part(["sam"], f"Next day on {LOC['hill']}, Sam yawns.",
             "Medium shot. Sam sits alone on the low stone wall, swinging his legs, and gives an enormous sleepy yawn "
             "with his eyes closed, then rubs his eyes with both fists. Only one boy in the whole shot; nobody "
             "else appears.", "a big yawn, a breeze, bleats", retention=alone("sam", extra=NOBODY)),
    22: say(22, ["sam"], f"On {LOC['hill']}, Sam shouts wolf again.",
            "Medium shot. Sam stands on the stone wall, waves his crook in the air and shouts down the hill with a "
            "pretend scared face. [{c1}] He shouts: {q}", HILL, lead=0.8, retention=alone("sam", extra=NOBODY)),
    23: part(["grandpa", "mrsplum", "mroak"], f"On {LOC['path']}, everyone runs up again.",
             "Wide side view. From left to right, Grandpa Ned, Mrs. Plum and Mr. Oak run up the winding dirt path "
             "from left to right again, stumbling and puffing.", "running footsteps, puffing",
             retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    24: part(["mrsplum"], f"On {LOC['path']}, Mrs. Plum runs with a frying pan.",
             "Medium side view. Mrs. Plum runs from left to right up the path; her right hand tightly grips the "
             "wooden handle of a black frying pan, held in front of her chest. The pan never leaves her hand. Her "
             "yellow headscarf flaps.", "running footsteps, a clanging pan",
             retention=alone("mrsplum", extra=NOBODY)),
    25: say(25, ["sam"], f"On {LOC['hill']}, Sam laughs again.",
            "Medium shot. Sam sits on the stone wall and slaps his knee, laughing and pointing down the path. [{c1}] "
            "He laughs: {q}", HILL, lead=1.0, retention=alone("sam", extra=NOBODY)),
    26: say(26, ["mrsplum"], f"On {LOC['hill']}, Mrs. Plum scolds Sam.",
            "Medium close-up. Mrs. Plum, puffing, points her frying pan at someone off screen, her cheeks red and "
            "her eyebrows down. [{c1}] She says crossly: {q}", HILL, lead=0.8,
            retention=alone("mrsplum", extra=NOBODY)),
    27: part(["grandpa"], f"On {LOC['path']}, Grandpa shakes his head.",
             "Medium shot. Grandpa Ned stops on the path, looks back up the hill sadly over his round glasses, shakes "
             "his head slowly and walks away with his stick.", "slow footsteps, a sad sigh",
             retention=alone("grandpa", extra=NOBODY)),
    28: part(["sam", "woolly"], f"At sunset on {LOC['hill']}, Woolly turns away from Sam.",
             "Medium side two-shot at sunset. Sam on the left reaches out to pat tiny Woolly the lamb; Woolly on the "
             "right turns her head away from him and sits down with her back to him.", "a tiny bell, evening birds",
             retention=keep("sam", "woolly", extra=NOBODY)),
    29: say(29, ["sam", "woolly"], f"At sunset on {LOC['hill']}, Sam asks Woolly what's wrong.",
            "Medium side two-shot at sunset. Sam on the left kneels in the grass beside Woolly the lamb on the right "
            "and shrugs, his smile fading. [{c1}] Sam says: {q}", HILL, lead=1.0,
            retention=keep("sam", "woolly", extra=NOBODY)),
    30: part([], f"At night at {LOC['forest']}, two yellow eyes.",
             "Close shot at night: dark pine branches and ferns at the edge of the forest; deep in the shadows, two "
             "glowing yellow eyes blink slowly.", "an owl, crickets, a soft growl",
             retention=EMPTY + " Only two glowing eyes in the dark bushes; no animal body is visible." + NOBODY),
    # ---------------- act 4: the real wolf ----------------
    31: part(["wolf"], f"Morning at {LOC['forest']}, the wolf creeps out.",
             "Medium side view. The skinny grey wolf tiptoes out from between the pine trees from left to right, "
             "low to the ground, his bushy tail swishing.", "creeping paws, snapping twigs",
             retention=alone("wolf", extra=NOBODY)),
    32: part(["wolf"], f"At {LOC['forest']}, the wolf licks his lips.",
             "Close-up. The skinny grey wolf peeks over a fern, licks his lips with a long pink tongue and wiggles "
             "his eyebrows with a sly, silly grin.", "a sly sniff, a silly slurp", retention=alone("wolf", extra=NOBODY)),
    33: say(33, ["sam"], f"On {LOC['hill']}, Sam sees the real wolf.",
            "Medium close-up. Sam's eyes go wide with real fear; he drops his crook, points towards the forest and "
            "shouts with all his might. [{c1}] He shouts: {q}", HILL, lead=0.8,
            retention=alone("sam", extra=NOBODY)),
    34: part(["grandpa", "mrsplum", "mroak"], f"In {LOC['village']}, everyone hears the shout.",
             "Medium wide side view by the well. From left to right, Grandpa Ned, Mrs. Plum and Mr. Oak look up "
             "towards the hill for a moment, then roll their eyes and go back to their work.",
             "a distant shout, a sigh, chopping", retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    35: say(35, ["mroak"], f"In {LOC['village']}, Mr. Oak won't be fooled.",
            "Medium shot. Mr. Oak keeps chopping logs with his axe, shaking his head without looking up. [{c1}] He "
            "grumbles: {q}", VILLAGE, lead=1.0, retention=alone("mroak", extra=NOBODY)),
    36: part(["sam"], f"On {LOC['hill']}, nobody comes.",
             "Medium shot from behind Sam on the hilltop: Sam stands alone looking down at the empty dirt path to "
             "the village; nobody is coming; his shoulders drop.", "wind, silence, a worried gulp",
             retention=alone("sam", extra=" The path below is completely empty." + NOBODY)),
    37: part(["wolf"], f"On {LOC['hill']}, the wolf chases the sheep.",
             "Wide shot of the hilltop. The skinny grey wolf leaps out of the ferns, and the fluffy white sheep scatter "
             "and run away in every direction, bleating, towards the forest; the wolf runs after them.",
             "frightened bleats, running hooves, a silly howl",
             retention="The skinny grey wolf is the only wolf; the other animals are fluffy white sheep; nobody is "
                       "caught or hurt." + NOBODY),
    38: say(38, ["sam", "wolf"], f"On {LOC['hill']}, Sam tries to shoo the wolf.",
            "Medium side two-shot. Sam on the left waves his wooden crook and stamps his foot; the skinny grey wolf "
            "on the right jumps back in surprise, then sticks out his tongue and runs off to the right. [{c1}] Sam "
            "shouts: {q}", HILL, lead=0.8, retention=keep("sam", "wolf", extra=NOBODY)),
    39: part([], f"On {LOC['hill']}, the hill is empty.",
             "Wide shot of the empty grassy hilltop: only a few tufts of white wool blowing across the grass under "
             "the lone apple tree; the forest edge is dark and quiet.", "wind, a distant howl",
             retention=EMPTY + NOBODY),
    40: part(["sam"], f"On {LOC['hill']}, Sam cries.",
             "Medium shot. Sam sits on the stone wall alone, hugs his knees and cries, big tears rolling down his "
             "cheeks, his red woolly cap in his hands.", "soft sobs, wind", retention=alone("sam", extra=NOBODY)),
    # ---------------- act 5: sorry, and the search ----------------
    41: part(["sam"], f"On {LOC['path']}, Sam runs down to the village.",
             "Wide side view. Sam runs from left to right down the winding dirt path towards the village as fast as "
             "he can, wiping his eyes.", "running footsteps, puffing", retention=alone("sam", extra=NOBODY)),
    42: say(42, ["sam", "grandpa"], f"In {LOC['village']}, Sam says sorry.",
            "Medium side two-shot by the well. Sam on the left, teary-eyed, holds his cap in both hands; Grandpa Ned "
            "on the right listens, leaning on his stick. [{c1}] Sam sobs: {q}", VILLAGE, lead=0.8,
            retention=keep("sam", "grandpa", extra=NOBODY)),
    43: say(43, ["grandpa", "sam"], f"In {LOC['village']}, Grandpa explains.",
            "Medium side two-shot. Grandpa Ned on the left kneels down to Sam's height and puts a kind hand on his "
            "shoulder; Sam on the right looks down at his feet. [{c1}] Grandpa says gently: {q}", VILLAGE, lead=1.0,
            retention=keep("grandpa", "sam", extra=NOBODY)),
    44: say(44, ["grandpa", "mrsplum", "mroak"], f"In {LOC['village']}, Grandpa calls everyone to help.",
            "Medium wide side view by the well. From left to right, Grandpa Ned stands up and waves his walking "
            "stick, and Mrs. Plum and Mr. Oak nod and roll up their sleeves. [{c1}] Grandpa calls: {q}", VILLAGE,
            lead=1.0, retention=keep("grandpa", "mrsplum", "mroak", extra=NOBODY)),
    45: part(["sam", "grandpa", "mrsplum", "mroak"], f"At {LOC['forest']}, everyone searches.",
             "Wide side view at the forest edge. From left to right, Sam, Grandpa Ned, Mrs. Plum and Mr. Oak search "
             "together, peeking behind bushes and under ferns.", "rustling bushes, calls, birds",
             retention=keep("sam", "grandpa", "mrsplum", "mroak", extra=NOBODY)),
    46: part([], f"At {LOC['forest']}, the sheep come out safe.",
             "Medium wide shot at the forest edge. One by one, fluffy white sheep poke their heads out of the bushes "
             "and trot out into the sunshine, safe and sound, bleating happily.", "happy bleats, rustling leaves",
             retention=EMPTY + FLOCK),
    47: say(47, ["sam", "woolly"], f"At {LOC['forest']}, Sam finds Woolly.",
            "Medium side two-shot. Sam on the left kneels by a hollow log; tiny Woolly the lamb on the right pokes "
            "her head out of the log, her blue bell tinkling, and he hugs her. [{c1}] Sam cries happily: {q}", FOREST,
            lead=1.0, retention=keep("sam", "woolly", extra=NOBODY)),
    48: part(["sam"], f"Back on {LOC['hill']}, Sam counts the sheep.",
             "Medium wide shot on the hilltop. Sam stands among the fluffy white sheep, counting them on his fingers, "
             "and smiles with relief.", "bleats, birds, a happy sigh",
             retention=alone("sam", extra=FLOCK)),
    49: say(49, ["sam", "grandpa"], f"On {LOC['hill']}, Sam makes a promise.",
            "Medium side two-shot. Sam on the left puts his hand on his heart and looks up at Grandpa Ned on the "
            "right, who smiles kindly. [{c1}] Sam says: {q}", HILL, lead=1.0,
            retention=keep("sam", "grandpa", extra=NOBODY)),
    50: part(["sam", "woolly"], f"Ending: sunset on {LOC['hill']}.",
             "Wide side view at sunset. Sam sits under the lone apple tree with tiny Woolly the lamb curled up beside "
             "him, the sheep grazing around them, the sky orange and pink over the little village.",
             "evening birds, a tiny bell, soft bleats", retention=keep("sam", "woolly", extra=FLOCK)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {HILL: "hill_bed", VILLAGE: "village_bed", FOREST: "forest_bed"})
SPOT = {}
SFX = {
    "hill_bed": (24.0, "field recording of a breezy grassy hilltop, distant sheep, birdsong, calm continuous "
                       "ambience"),
    "village_bed": (24.0, "field recording of a quiet country village morning, birds, a distant cockerel, calm "
                          "continuous ambience"),
    "forest_bed": (24.0, "field recording of a calm pine forest edge, birdsong, rustling leaves, calm continuous "
                         "ambience"),
}
MUSIC = {
    "theme": (52, "cheerful pastoral children's music, flute, acoustic guitar and pizzicato strings, a shepherd boy "
                  "and his sheep, storybook, instrumental, medium tempo"),
    "bored": (48, "lazy sleepy children's music, bassoon, soft clarinet and plucked strings, a bored afternoon, "
                  "storybook comedy, instrumental, slow tempo"),
    "trick": (88, "cheeky comic children's music, clarinet, tuba, xylophone and snare, a silly trick and people "
                  "running uphill, storybook comedy, instrumental, bouncy tempo"),
    "again": (80, "comic grumpy children's music, bassoon, tuba and pizzicato strings, a second trick, storybook "
                  "comedy, instrumental, medium tempo"),
    "wolf": (96, "tense but gentle children's music, low strings, timpani and woodwinds, a sneaky wolf, storybook "
                 "adventure, instrumental, medium tempo"),
    "sorry": (40, "soft sad children's music, solo piano and strings, a boy says sorry, storybook, instrumental, "
                  "slow tempo"),
    "found": (60, "warm happy ending children's music, flute, acoustic guitar and strings, everyone safe at "
                  "sunset, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "bored": 6, "trick": 11, "again": 21, "wolf": 30, "sorry": 41, "found": 45}

POST = {
    "title": "The Boy Who Cried Wolf 🐺🐑 | Full Bedtime Story for Kids | Always Tell the Truth",
    "hook": ("Sam the shepherd boy is SO bored watching the sheep… so he shouts \"Wolf!\" just for fun. 🐺 Everyone "
             "runs up the hill — but there's no wolf! He does it again… and then one day a real wolf comes. 😮 Will "
             "anyone believe him now?\n"
             "A long 3D animated Aesop fable with read-along English subtitles and a gentle ending: the wolf only "
             "chases the sheep away, Sam says sorry, and everyone helps him bring every sheep home."),
    "lesson": "always tell the truth, so people will believe you when it really matters.",
    "ages": "3–8",
    "based_on": 'Based on Aesop\'s fable "The Boy Who Cried Wolf" (public domain), retold with original characters.',
    "chapters": {1: "Sam and Woolly", 6: "A bored shepherd", 11: "The first trick", 21: "The second trick",
                 30: "The real wolf", 41: "Sorry", 45: "Finding the sheep"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องเด็กเลี้ยงแกะ ข้อคิด: พูดความจริงเสมอ คนอื่นจะได้เชื่อเราเมื่อถึงเวลาสำคัญ"),
    "hashtags": ["theboywhocriedwolf", "bedtimestory", "kidsstory", "aesopfables", "honesty", "readalong"],
    "tags": ["the boy who cried wolf", "boy who cried wolf story", "aesop fables for kids", "honesty story for kids",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "เด็กเลี้ยงแกะ"],
    "thumb": "Sam shouting from the hilltop with the sly grey wolf peeking from the ferns (scenes 11 + 32), big text "
             "\"WOLF!\"",
    "video": "the_boy_who_cried_wolf_tela.mp4",
}
