"""Kids Tales — Stone Soup, LONG version (~6:48, 50 parts). European folk tale (public domain); original animal
characters. Storyboard: storyboard.md. A hungry traveller bear comes to a village where everyone hides their food;
he makes "stone soup" and one by one the curious villagers add something, until the whole village shares a feast.
The 2-minute version is kept as story_2min.py.bak (+ storyboard_2min.md, audio/lines_2min).
tela lessons built in: empty shots get a "no characters" retention; groups get exact counts and left-to-right
places; two-shots are side views with fixed sides; no signs or labels; props and colours named in the shot."""

SHORT = "ss"
TITLE = "Stone Soup"
SUBTITLE = "a folk tale about sharing"
MORAL = "Remember: when everyone shares a little, there's plenty for all!"
OUT_NAME = "stone_soup"

VOICES = {
    "BRUNO": ("en-US-BrianNeural", "-16%", "+0Hz", "rubberband=pitch=0.92:formant=preserved"),   # warm travelling bear
    "ROSIE": ("en-US-AnaNeural", "-8%", "+0Hz", "anull"),                                       # shy, then excited rabbit
    "GUS": ("en-US-EricNeural", "-14%", "+0Hz", "rubberband=pitch=1.08:formant=shifted"),        # grumpy-funny goat
    "PATTY": ("en-US-EmmaNeural", "-8%", "+0Hz", "anull"),                                       # cheerful pig
    "HATTIE": ("en-GB-MaisieNeural", "-6%", "+0Hz", "rubberband=pitch=1.18:formant=shifted"),    # tiny hedgehog
}
COLOR = {"N": "&H0000D7FF", "BRUNO": "&H0060A0D0", "ROSIE": "&H00B469FF", "GUS": "&H00F0B070",
         "PATTY": "&H0080C0FF", "HATTIE": "&H0080E080"}

LINES = [
    # act 1: a hungry traveller
    (1, "N", "Once upon a time, on a chilly autumn day, a long road wound over the hills."),
    (2, "N", "Along the road came Bruno the Bear, a traveller with an empty cooking pot."),
    (3, "BRUNO", "My tummy is rumbling! I hope someone can share a little food."),
    (4, "N", "Over the hill was a little village, with round cottages and smoking chimneys."),
    # act 2: hide the food!
    (5, "N", "But when the villagers saw a stranger coming, they hurried to hide their food."),
    (6, "N", "Patty the Pig hid her potatoes in the cupboard."),
    (7, "N", "And little Hattie the Hedgehog covered her mushrooms with a cloth."),
    (8, "ROSIE", "Sorry! We have no food to share!"),
    (9, "GUS", "Food? No, no, no! Not a single crumb!"),
    (10, "PATTY", "We hardly have enough for ourselves, I'm afraid."),
    # act 3: the magic stone
    (11, "N", "Bruno sat down by the old well, and he thought, and thought."),
    (12, "BRUNO", "I know! I'll make stone soup!"),
    (13, "N", "He built a little fire, filled his pot with water, and hung it up to boil."),
    (14, "BRUNO", "And now... my magic soup stone!"),
    (15, "N", "Plop! In went the stone."),
    (16, "N", "Rosie the Rabbit peeked out. She was very, very curious."),
    (17, "ROSIE", "Excuse me... what are you cooking?"),
    (18, "BRUNO", "Stone soup! The most delicious soup in the whole world!"),
    (19, "ROSIE", "Soup... from a stone? Really?"),
    (20, "BRUNO", "Mmm, it's good! But a carrot or two would make it even better."),
    (21, "ROSIE", "I have carrots! Wait right here!"),
    (22, "N", "Rosie came back with a big bunch of carrots, and in they went!"),
    # act 4: everyone adds something
    (23, "GUS", "Hmph! Soup from a stone? What nonsense!"),
    (24, "BRUNO", "Mmm, almost! A cabbage would make it just perfect."),
    (25, "GUS", "Well... I suppose I do have ONE cabbage."),
    (26, "N", "Gus trotted over, and plop! In went the cabbage."),
    (27, "PATTY", "Stone soup? Well, I could add some potatoes!"),
    (28, "N", "In went Patty's potatoes, one, two, three!"),
    (29, "HATTIE", "And I have mushrooms from the forest!"),
    (30, "N", "Hattie climbed up on a wooden box and dropped them in."),
    (31, "N", "Soon everyone was adding something: onions, beans, herbs, and a pinch of salt."),
    (32, "N", "The pot bubbled and steamed, and a wonderful smell drifted all through the village."),
    (33, "GUS", "Oh my... that smells wonderful!"),
    (34, "ROSIE", "Can we taste it now? Please?"),
    (35, "BRUNO", "Soon! Soup tastes best when friends eat it together."),
    # act 5: a feast for everyone
    (36, "N", "So Gus and Patty carried a long wooden table into the square."),
    (37, "N", "Rosie and Hattie brought bowls and spoons for everyone."),
    (38, "PATTY", "And fresh bread for everyone!"),
    (39, "N", "As the sun went down, warm lanterns glowed all around the square."),
    (40, "N", "Bruno filled every bowl right to the top."),
    (41, "N", "Then everyone sat down together to eat."),
    (42, "GUS", "This is the best soup I have ever tasted!"),
    (43, "HATTIE", "And there's plenty for everyone!"),
    (44, "ROSIE", "Look! The stone is still in the pot!"),
    (45, "ROSIE", "But Bruno... how can a stone make soup?"),
    (46, "BRUNO", "The stone didn't make the soup. You all did, by sharing!"),
    (47, "GUS", "And to think I almost hid my cabbage! Ha!"),
    # act 6: goodbye, Bruno
    (48, "BRUNO", "Keep the stone, Rosie. And always remember its secret!"),
    (49, "N", "Then Bruno waved goodbye and went on down the road."),
    (50, "N", "From then on, whenever the villagers made soup, they made it together."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "bruno": ("Bruno, a big friendly brown cartoon bear traveller with a green felt hat with a feather, a red scarf, "
              "a patched backpack and a big cooking pot hanging from it, standing upright."),
    "rosie": "Rosie, a small white cartoon rabbit with long ears, pink nose and a pink knitted scarf, standing upright.",
    "gus": ("Gus, a grey cartoon goat with little curved horns, a small beard and a brown waistcoat, grumpy but "
            "funny face, standing upright."),
    "patty": "Patty, a round pink cartoon pig with a blue headscarf and an apron, cheerful, standing upright.",
    "hattie": "Hattie, a little cartoon hedgehog with spiky brown quills, round glasses and a basket, standing upright.",
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "bruno": ("Bruno, the biggest, a big friendly brown cartoon bear in a green felt hat with a feather and a red "
              "scarf"),
    "rosie": "Rosie, a small white cartoon rabbit with long ears and a pink knitted scarf",
    "gus": "Gus, a grey cartoon goat with little curved horns, a small beard and a brown waistcoat",
    "patty": "Patty, a round pink cartoon pig with a blue-and-yellow headscarf and a white apron",
    "hattie": "Hattie, the smallest, a tiny cartoon hedgehog with spiky brown quills and round glasses",
}
_SHORTD = {"bruno": "big Bruno the brown bear in a green hat and red scarf",
           "rosie": "Rosie the small white rabbit in a pink scarf",
           "gus": "Gus the grey goat in a brown waistcoat",
           "patty": "Patty the round pink pig in a blue headscarf",
           "hattie": "tiny Hattie the hedgehog with round glasses"}
_NUM = {2: "two", 3: "three", 4: "four", 5: "five"}


def keep(*who):
    """exact-count retention for a shot with several characters"""
    names = [_SHORTD[c] for c in who]
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    return (f"Keep everyone the same for the whole clip: exactly {_NUM[len(who)]} animals, each appearing once: "
            f"{listed}. Never a copy of anyone and no other animals or people.")


VILLAGERS = ["rosie", "gus", "patty", "hattie"]
EMPTY = ("There are no characters in this shot, only the place itself. Keep the place, light and colours the same "
         "for the whole clip.")
LOC = {
    "road": "a winding country road over rolling autumn hills with orange and red trees, a chilly grey-gold sky",
    "village": ("a little village where only cartoon animals live, round wooden cottages with thatched roofs and colourful doors, orange "
                "autumn trees, chilly grey-gold afternoon light"),
    "square": ("the cobbled square of a little animal village, with a round stone well, orange autumn leaves on the cobbles, little "
               "thatched cottages all around"),
    "kitchen": "a cosy cottage kitchen with a wooden cupboard, a little window and copper pans",
    "evening": ("the village square at dusk, warm lanterns strung between the cottages, a long wooden table and a big "
                "black pot over a campfire"),
    "morning": "the village at sunrise, misty golden light and frosty orange leaves",
}

SHOT = "[Shot 1 | 0.0-8.0s] "


def part(who, summary, shot, sound, cues=None, lead=1.4, **kw):
    p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    return p


PARTS = {
    # ---------------- act 1: a hungry traveller ----------------
    1: part([], f"Opening: {LOC['road']}.",
            "Wide establishing shot, slow push-in along a winding country road over rolling autumn hills, orange and "
            "red trees, leaves blowing across the road, and far away a little village with thatched roofs and "
            "smoking chimneys.", "chilly autumn wind, rustling leaves, distant crows", retention=EMPTY),
    2: part(["bruno"], f"On {LOC['road']}, Bruno walks towards the village.",
            "Wide side view of the country road. Bruno walks from left to right along the road with his patched "
            "backpack, his little black cooking pot swinging from its strap, autumn leaves swirling around him.",
            "chilly wind, footsteps on the road, rustling leaves"),
    3: part(["bruno"], f"On {LOC['road']}, Bruno's tummy rumbles.",
            "Medium close-up on the road. Bruno stops, rubs his rumbling tummy with both paws, then looks hopefully "
            "ahead towards the village. [{c1}] He says: " + q(3), "road ambience", cues=["p03_1_bruno.wav"],
            lead=1.6),
    4: part([], f"Establishing: {LOC['village']}.",
            "Wide establishing shot, slow push-in over the thatched roofs of the little village, smoke curling from "
            "the chimneys, orange leaves drifting down onto the cobbled lanes.",
            "village wind, rustling leaves, distant hens clucking", retention=EMPTY),
    # ---------------- act 2: hide the food! ----------------
    5: part(["gus"], f"In {LOC['village']}, Gus hides his cabbage.",
            "Medium shot at the blue door of a little thatched cottage. Gus spots someone far away, gasps, grabs a "
            "big green cabbage from a barrel by the door, hides it behind his back and hurries inside, shutting the "
            "door.", "village wind, a door slamming"),
    6: part(["patty"], f"In {LOC['kitchen']}, Patty hides her potatoes.",
            "Medium shot inside the cosy cottage kitchen. Patty pushes a sack of potatoes into a wooden cupboard, "
            "shuts the cupboard doors and leans her back against them, glancing nervously at the window.",
            "cosy kitchen, a cupboard door creaking shut"),
    7: part(["hattie"], f"In {LOC['village']}, Hattie covers her mushrooms.",
            "Medium close-up on a little doorstep with red flowers in pots. Tiny Hattie quickly covers her basket of "
            "brown mushrooms with a red checked cloth and looks left and right through her round glasses.",
            "village wind, rustling leaves"),
    8: part(["bruno", "rosie"], f"In {LOC['village']}, Rosie says she has no food to share.",
            "Medium side two-shot at a little cottage with a round pink door. Bruno stands on the left and knocks "
            "politely; on the right the door opens a crack and Rosie peeks out. [{c1}] She says nervously: " + q(8)
            + " and shuts the door.", "village ambience", cues=["p08_1_rosie.wav"], lead=2.2,
            retention=keep("bruno", "rosie")),
    9: part(["bruno", "gus"], f"In {LOC['village']}, Gus says there is no food.",
            "Medium side two-shot at the blue cottage. Gus leans out over the top of his half-open stable door on "
            "the right, shaking his head, while Bruno stands on the left with his paws together. [{c1}] Gus says: "
            + q(9), "village ambience", cues=["p09_1_gus.wav"], lead=1.6, retention=keep("bruno", "gus")),
    10: part(["patty"], f"In {LOC['village']}, Patty says they barely have enough.",
             "Medium close-up of a round cottage window with yellow shutters. Patty leans out of the window and "
             "shakes her head sadly. [{c1}] She says: " + q(10) + " Then she closes the shutters.",
             "village ambience", cues=["p10_1_patty.wav"], lead=1.4),
    # ---------------- act 3: the magic stone ----------------
    11: part(["bruno"], f"In {LOC['square']}, Bruno sits by the well and thinks.",
             "Medium wide shot of the empty cobbled square. Bruno sits on the edge of the round stone well, chin on "
             "his paw, thinking hard, while orange leaves drift down around him.",
             "quiet square, wind, falling leaves"),
    12: part(["bruno"], f"In {LOC['square']}, Bruno has an idea.",
             "Medium close-up by the stone well. Bruno's face lights up with a big smile and he raises one paw in the "
             "air. [{c1}] He says: " + q(12), "square ambience", cues=["p12_1_bruno.wav"], lead=1.6),
    13: part(["bruno"], f"In {LOC['square']}, Bruno hangs his pot over a little fire.",
             "Medium shot in the middle of the square. Bruno hangs his black cooking pot full of water on a little "
             "iron tripod over a small crackling campfire, and the water begins to steam.",
             "crackling campfire, water sloshing"),
    14: part(["bruno"], f"In {LOC['square']}, Bruno shows his magic soup stone.",
             "Close-up by the campfire. Bruno takes a smooth round grey stone out of his pocket, polishes it on his "
             "red scarf and holds it up proudly in the firelight. [{c1}] He says: " + q(14), "fire ambience",
             cues=["p14_1_bruno.wav"], lead=2.4),
    15: part(["bruno"], f"In {LOC['square']}, the stone goes into the pot.",
             "Close-up of the steaming black pot over the campfire. Bruno's paw drops the smooth grey stone into the "
             "water, plop, with a little splash, and Bruno smiles and stirs with a long wooden spoon.",
             "a plop and a splash, crackling fire"),
    16: part(["rosie"], f"In {LOC['square']}, Rosie peeks out from behind the well.",
             "Medium shot. Rosie peeks out from behind the round stone well, her long ears appearing first, then her "
             "big curious eyes looking towards the steaming pot.", "crackling fire, soft wind"),
    17: part(["rosie", "bruno"], f"In {LOC['square']}, Rosie asks what Bruno is cooking.",
             "Medium side two-shot by the campfire. Rosie tiptoes up on the left; Bruno stands on the right stirring "
             "the black pot with a long wooden spoon. [{c1}] Rosie asks shyly: " + q(17), "fire ambience",
             cues=["p17_1_rosie.wav"], lead=1.8, retention=keep("rosie", "bruno")),
    18: part(["bruno"], f"In {LOC['square']}, Bruno says it is stone soup.",
             "Medium close-up. Bruno stirs the steaming black pot with his long wooden spoon and grins proudly. "
             "[{c1}] He says: " + q(18), "fire ambience", cues=["p18_1_bruno.wav"], lead=1.2),
    19: part(["rosie"], f"In {LOC['square']}, Rosie is puzzled.",
             "Medium close-up. Rosie tilts her head, one long ear flopping over, and blinks at the pot in surprise. "
             "[{c1}] She says: " + q(19), "fire ambience", cues=["p19_1_rosie.wav"], lead=1.6),
    20: part(["bruno"], f"In {LOC['square']}, Bruno tastes and hints at carrots.",
             "Medium close-up. Bruno sips soup from his wooden spoon, smacks his lips, then taps his chin "
             "thoughtfully. [{c1}] He says: " + q(20), "fire ambience", cues=["p20_1_bruno.wav"], lead=1.6),
    21: part(["rosie"], f"In {LOC['square']}, Rosie runs home for carrots.",
             "Medium shot. Rosie's long ears pop straight up with excitement. [{c1}] She says: " + q(21)
             + " Then she hops away quickly towards her round pink door.", "fire ambience",
             cues=["p21_1_rosie.wav"], lead=1.0),
    22: part(["rosie", "bruno"], f"In {LOC['square']}, Rosie drops carrots into the pot.",
             "Medium side two-shot by the campfire. Rosie hops up on the left with an armful of orange carrots and "
             "drops them into the black pot, splash! Bruno, on the right, claps his paws happily.",
             "splashes, crackling fire, happy laughter", retention=keep("rosie", "bruno")),
    # ---------------- act 4: everyone adds something ----------------
    23: part(["gus"], f"In {LOC['village']}, Gus scoffs from his door.",
             "Medium shot at the blue cottage. Gus leans on his half-open stable door with his arms crossed and a "
             "grumpy frown, peering towards the square. [{c1}] He says: " + q(23), "village ambience",
             cues=["p23_1_gus.wav"], lead=1.4),
    24: part(["bruno"], f"In {LOC['square']}, Bruno sniffs the soup and winks towards the cottages.",
             "Medium close-up by the campfire. Bruno holds only his long wooden spoon. He sniffs the steam from the "
             "black pot, then turns towards the cottages with a cheeky wink. [{c1}] He says loudly: " + q(24),
             "fire ambience", cues=["p24_1_bruno.wav"], lead=1.6, seed=4024,
             retention="Bruno's paws hold only the wooden spoon for the whole clip; there are no vegetables anywhere."),
    25: part(["gus"], f"In {LOC['village']}, Gus brings out his one cabbage.",
             "Medium close-up at the blue cottage. Gus looks left and right, scratches his little beard, then brings "
             "out ONE single big green cabbage from behind his back and holds it up with both hooves. [{c1}] He "
             "says: " + q(25), "village ambience", cues=["p25_1_gus.wav"], lead=2.0, seed=4025,
             retention="There is exactly one cabbage, held in both of Gus's hooves. Never a second cabbage."),
    26: part(["gus", "bruno"], f"In {LOC['square']}, Gus adds the cabbage.",
             "Medium side two-shot by the campfire. Gus trots up on the left and drops the big green cabbage into the "
             "black pot, plop! Bruno, on the right, grins and stirs.", "a big plop, crackling fire",
             retention=keep("gus", "bruno")),
    27: part(["patty"], f"In {LOC['square']}, Patty comes with potatoes.",
             "Medium shot in the cobbled square. Patty walks up smiling with a basket full of potatoes on her arm. "
             "[{c1}] She says: " + q(27), "fire ambience", cues=["p27_1_patty.wav"], lead=1.4),
    28: part(["patty", "bruno"], f"In {LOC['square']}, Patty tips in her potatoes.",
             "Medium side two-shot by the campfire. Patty, on the left, tips her potatoes into the black pot one, "
             "two, three, splash, splash, splash! Bruno, on the right, stirs and laughs.",
             "three splashes, crackling fire", retention=keep("patty", "bruno")),
    29: part(["hattie"], f"In {LOC['square']}, Hattie brings mushrooms.",
             "Medium shot. Tiny Hattie scurries across the cobbles holding up her basket of brown mushrooms, pushing "
             "up her round glasses with a big smile. [{c1}] She says: " + q(29), "fire ambience",
             cues=["p29_1_hattie.wav"], lead=1.6),
    30: part(["hattie"], f"In {LOC['square']}, Hattie drops the mushrooms in.",
             "Medium shot by the campfire. Tiny Hattie climbs up onto a wooden box next to the steaming black pot and "
             "drops her brown mushrooms in, one by one.", "little plops, crackling fire"),
    31: part(["bruno"], f"In {LOC['square']}, more food goes into the pot.",
             "Close-up looking down into the big bubbling black pot over the campfire, the whole time. Bruno's big "
             "furry brown paw stirs the soup with a long wooden spoon, while onions, potatoes, green beans and fresh "
             "herbs tumble into the pot one after another from a wooden bowl tipped at the top edge of the frame, "
             "splash!",
             "bubbling pot, splashes, crackling fire", seed=4031,
             retention=("The only paw in the shot is Bruno's big furry brown bear paw holding the wooden spoon. "
                        "Nobody else is in the shot: no hands, no arms and no people ever appear.")),
    32: part(["bruno"], f"In {LOC['square']}, the pot bubbles and smells wonderful.",
             "Medium wide shot of the square. Bruno stirs the big bubbling black pot, and swirls of golden steam rise "
             "up and drift between the thatched cottages.", "bubbling pot, crackling fire, soft wind"),
    33: part(["gus"], f"In {LOC['square']}, Gus sniffs the soup.",
             "Medium close-up. Gus closes his eyes, lifts his nose high and sniffs the air dreamily, a big happy "
             "smile spreading across his face. [{c1}] He says: " + q(33), "fire ambience",
             cues=["p33_1_gus.wav"], lead=2.2),
    34: part(["rosie", "bruno"], f"In {LOC['square']}, Rosie asks to taste.",
             "Medium side two-shot by the pot. Rosie, on the left, bounces up and down with excitement, holding a "
             "little wooden bowl; Bruno, on the right, stirs. [{c1}] Rosie says: " + q(34), "fire ambience",
             cues=["p34_1_rosie.wav"], lead=1.4, retention=keep("rosie", "bruno")),
    35: part(["bruno"], f"In {LOC['square']}, Bruno says soup is best with friends.",
             "Medium close-up. Bruno winks and lifts his long wooden spoon like a conductor's baton. [{c1}] He says: "
             + q(35), "fire ambience", cues=["p35_1_bruno.wav"], lead=1.2),
    # ---------------- act 5: a feast for everyone ----------------
    36: part(["gus", "patty"], f"In {LOC['square']}, Gus and Patty carry a long table.",
             "Wide side view of the square. Gus and Patty carry a long wooden table together from left to right, "
             "Gus at the front end and Patty at the back end, both smiling.", "footsteps, a table bumping, laughter",
             retention=keep("gus", "patty")),
    37: part(["rosie", "hattie"], f"In {LOC['square']}, Rosie and Hattie set the table.",
             "Medium side two-shot at the long wooden table. From the very first frame, Rosie stands on the left "
             "setting out blue bowls one by one, and tiny Hattie stands on a little stool on the right, putting a "
             "wooden spoon beside each bowl. Both stay in their places the whole time.", "clinking bowls, soft wind",
             seed=4037, retention=keep("rosie", "hattie") + " Never a second hedgehog."),
    38: part(["patty"], f"In {LOC['square']}, Patty brings bread.",
             "Medium shot at the long table. Patty puts down a wooden tray of golden round loaves of bread and spreads "
             "her arms wide, beaming. [{c1}] She says: " + q(38), "fire ambience", cues=["p38_1_patty.wav"],
             lead=2.0),
    39: part([], f"Dusk: {LOC['evening']}.",
             "Wide shot of the village square at dusk. As the sky turns pink and orange, the lanterns strung between "
             "the cottages light up one by one over the long wooden table, and the big black pot steams beside it.",
             "evening crickets, crackling fire", retention=EMPTY),
    40: part(["bruno"], f"In {LOC['evening']}, Bruno fills the bowls.",
             "Medium shot in the warm lantern light. Bruno ladles steaming soup from the big black pot into the blue "
             "bowls along the long table, filling each one to the top.", "ladling soup, crickets, crackling fire"),
    41: part(["hattie", "rosie", "bruno", "patty", "gus"], f"In {LOC['evening']}, everyone eats together.",
             "Wide shot of the long table in the lantern light, seen from the front. Five friends sit side by side "
             "along the far side of the table, facing the camera, from left to right: tiny Hattie, Rosie, big Bruno "
             "in the middle, Patty and Gus. They lift their spoons and start eating, smiling.",
             "happy chatter, clinking spoons, crickets", retention=keep("hattie", "rosie", "bruno", "patty", "gus")),
    42: part(["gus"], f"In {LOC['evening']}, Gus loves the soup.",
             "Medium close-up of Gus alone at the end of the long table in the lantern light; behind him are only "
             "the glowing cottage windows and the strings of lanterns. Gus slurps soup from his spoon and his eyes go "
             "wide with delight. [{c1}] He says: " + q(42), "evening ambience", cues=["p42_1_gus.wav"], lead=1.8,
             seed=4042, retention=("Gus is the only character in the shot for the whole clip. Only animals live in "
                                   "this village; there are no humans anywhere.")),
    43: part(["hattie", "patty"], f"In {LOC['evening']}, Hattie and Patty laugh together.",
             "Medium side two-shot at the table in the lantern light. Tiny Hattie, on the left, holds up her bowl, "
             "and Patty, on the right, laughs and passes her a loaf of bread. [{c1}] Hattie says: " + q(43),
             "evening ambience", cues=["p43_1_hattie.wav"], lead=1.6, retention=keep("hattie", "patty")),
    44: part(["rosie"], f"In {LOC['evening']}, Rosie finds the stone in the pot.",
             "Medium close-up in the lantern light. Rosie peers over the rim of the nearly empty black pot, then "
             "points down at the smooth grey stone at the bottom. [{c1}] She says: " + q(44), "evening ambience",
             cues=["p44_1_rosie.wav"], lead=2.2),
    45: part(["rosie", "bruno"], f"In {LOC['evening']}, Rosie asks how a stone can make soup.",
             "Medium side two-shot in the lantern light. Rosie, on the left, holds up the smooth grey stone and looks "
             "up at Bruno, on the right, puzzled. [{c1}] She asks: " + q(45), "evening ambience",
             cues=["p45_1_rosie.wav"], lead=1.4, retention=keep("rosie", "bruno")),
    46: part(["rosie", "bruno"], f"In {LOC['evening']}, Bruno tells the secret.",
             "Medium side two-shot in the lantern light. Bruno, on the right, kneels down beside Rosie, on the left, "
             "smiles warmly and points towards the long table. [{c1}] He says: " + q(46), "evening ambience",
             cues=["p46_1_bruno.wav"], lead=1.0, retention=keep("rosie", "bruno")),
    47: part(["gus"], f"In {LOC['evening']}, Gus laughs at himself.",
             "Medium close-up at the table in the lantern light. Gus laughs, a little embarrassed, and rubs the back "
             "of his head. [{c1}] He says: " + q(47), "evening ambience", cues=["p47_1_gus.wav"], lead=1.4),
    # ---------------- act 6: goodbye, Bruno ----------------
    48: part(["rosie", "bruno"], f"In {LOC['morning']}, Bruno gives Rosie the stone.",
             "Medium side two-shot at sunrise. Bruno, on the right, wearing his backpack, gently puts the smooth grey "
             "stone into Rosie's paws; Rosie, on the left, holds it close. [{c1}] Bruno says: " + q(48),
             "morning ambience", cues=["p48_1_bruno.wav"], lead=1.8, retention=keep("rosie", "bruno")),
    49: part(["bruno"], f"On {LOC['road']} at sunrise, Bruno walks away.",
             "Wide shot from behind on the country road at sunrise. Bruno walks away down the road towards the "
             "golden hills, then turns and waves his green hat goodbye.", "morning birds, footsteps on the road"),
    50: part(VILLAGERS, f"Ending: {LOC['square']} in golden morning light; the four animal friends cook together.",
             "Medium wide shot in golden morning light. From the very first frame to the last, the same four animal "
             "friends stand around the big black pot over the campfire, from left to right: Rosie, Gus, Patty and "
             "tiny Hattie, each adding something to the soup and laughing together. The camera stays on them and "
             "the pot, and nobody else comes into the shot.", "morning birds, crackling fire, happy laughter",
             seed=3050, retention=keep(*VILLAGERS) + " Only animals live in this village; there are no humans."),
}

NARR_AT = {p: 0.8 for p, w, t in LINES if w == "N"}
_BED = {"road ambience": "road_bed", "village ambience": "village_bed", "square ambience": "village_bed",
        "fire ambience": "fire_bed", "evening ambience": "evening_bed", "morning ambience": "morning_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "road_bed": (24.0, "field recording of a chilly autumn country road, wind over the hills, dry leaves rustling, a "
                       "distant crow, calm continuous ambience"),
    "village_bed": (24.0, "field recording of a quiet country village on an autumn afternoon, gentle wind, leaves "
                          "rustling, distant hens clucking, calm continuous ambience"),
    "fire_bed": (24.0, "field recording of a small crackling campfire in a quiet village square, a pot of soup "
                       "gently bubbling, soft wind, calm continuous ambience"),
    "evening_bed": (24.0, "field recording of a calm autumn evening in a village, crickets chirping, a crackling "
                          "campfire, calm continuous ambience"),
    "morning_bed": (24.0, "field recording of an early autumn morning in the countryside, many songbirds singing, "
                          "gentle breeze, calm continuous ambience"),
}
MUSIC = {
    "theme": (40, "cheerful wandering children's music, acoustic guitar, accordion and flute, an autumn road, "
                  "storybook, instrumental, medium tempo"),
    "hide": (58, "funny sneaky children's music, pizzicato strings, bassoon and clarinet, hiding things away, a "
                 "little sad and comic, storybook, instrumental, medium tempo"),
    "stone": (105, "curious magical children's music, celesta, harp, pizzicato strings and flute, a clever idea, "
                   "storybook, instrumental, medium tempo"),
    "soup": (115, "bouncy playful children's music, pizzicato strings, accordion, glockenspiel and woodblocks, "
                  "cooking together, building excitement, storybook, instrumental, medium tempo"),
    "feast": (105, "warm happy children's music, acoustic guitar, accordion, flute and strings, an evening feast "
                   "with friends, cosy and joyful, storybook, instrumental, medium tempo"),
    "farewell": (40, "gentle warm children's music, acoustic guitar, flute and soft strings, a fond goodbye at "
                     "sunrise and a happy ending, storybook, instrumental, slow tempo"),
}
MUSIC_AT = {"theme": 1, "hide": 5, "stone": 11, "soup": 23, "feast": 36, "farewell": 48}

POST = {
    "title": "Stone Soup 🍲🐻 | Full Bedtime Story for Kids | The Magic of Sharing",
    "hook": ("A hungry traveller, Bruno the Bear, comes to a little village... but everyone hides their food! 🥕🥬 "
             "So Bruno takes out a smooth grey stone and starts cooking STONE SOUP. One by one, the curious "
             "villagers bring a carrot, a cabbage, potatoes and mushrooms... and soon the whole village shares a "
             "wonderful feast. 🍲✨\n"
             "A long, gentle 3D animated folk tale with read-along English subtitles and a warm ending about "
             "sharing and friendship."),
    "lesson": "when everyone shares a little, there's plenty for all.",
    "ages": "3–8",
    "based_on": ('Based on the European folk tale "Stone Soup" (public domain), retold with original animal '
                 "characters."),
    "chapters": {1: "A hungry traveller", 5: "Hide the food!", 11: "Bruno's magic stone", 16: "A carrot or two",
                 23: "Cabbage, potatoes and mushrooms", 36: "A feast for everyone", 44: "The secret of the stone",
                 48: "Goodbye, Bruno"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องซุปก้อนหิน ข้อคิด: เมื่อทุกคนแบ่งปันกันคนละนิด ก็มีพอสำหรับทุกคน"),
    "hashtags": ["stonesoup", "bedtimestory", "kidsstory", "folktale", "sharing", "readalong"],
    "tags": ["stone soup", "stone soup story", "story about sharing", "sharing is caring",
             "bedtime stories for kids", "folk tales for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ซุปก้อนหิน"],
    "thumb": "Bruno holding up the shiny grey stone over the steaming pot (scene 14), big text \"MAGIC STONE?\"",
    "video": "stone_soup_tela.mp4",
}
