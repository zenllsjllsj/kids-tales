"""Kids Tales — Jack and the Beanstalk, LONG version (~6:48, 50 parts). English folk tale (public domain), after
Benjamin Tabart's 1807 telling where the giant had taken the hen and the harp from Jack's family long ago, so Jack
is bringing them home. Original characters and designs. Gentle for ages 5–10: the giant is big, loud and grumpy but
never hurts anyone; he scrambles back to his cloud before the beanstalk falls, and his kind wife tells him it serves
him right. Outline: outline.md. Storyboard: storyboard.md.
tela lessons built in: empty shots get a "no characters" retention; groups get exact counts and left-to-right places;
two-shots are side views with fixed sides; a character who is "met" or "seen" is in the shot from frame 1; tiny
props sit on an open palm towards the camera; no signs anywhere (H3 writes garbled text on them); Jack and the
giants share a shot only where the scale is spelled out (low angle, giant far above)."""

SHORT = "jab"
TITLE = "Jack and the Beanstalk"
SUBTITLE = "an English fairy tale"
MORAL = "Remember: be brave, be clever, and keep your family close!"
OUT_NAME = "jack_and_the_beanstalk"

VOICES = {
    "JACK": ("en-GB-ThomasNeural", "-6%", "+0Hz", "rubberband=pitch=1.24:formant=shifted"),         # 10-year-old boy
    "MUM": ("en-US-JennyNeural", "-12%", "+0Hz", "anull"),                                          # kind, tired
    "BEANMAN": ("en-US-BrianNeural", "-10%", "+0Hz", "rubberband=pitch=1.16:formant=preserved"),    # funny old man
    "GIANT": ("en-GB-RyanNeural", "-16%", "+0Hz",
              "rubberband=pitch=0.8:formant=shifted,aecho=0.8:0.6:45:0.25"),                          # big, grumpy
    "MRSG": ("en-GB-LibbyNeural", "-10%", "+0Hz", "rubberband=pitch=0.88:formant=shifted"),          # giant's kind wife
    "HARP": ("en-GB-MaisieNeural", "-4%", "+0Hz", "rubberband=pitch=1.1:formant=shifted"),           # little singing harp
}
COLOR = {"N": "&H0000D7FF", "JACK": "&H0050C050", "MUM": "&H00F0B070", "BEANMAN": "&H00D070B0",
         "GIANT": "&H004080FF", "MRSG": "&H0080E0A0", "HARP": "&H0050E0FF"}

LINES = [
    # act 1: five magic beans
    (1, "N", "Once upon a time, in a little cottage by a green valley, lived a boy named Jack and his mum."),
    (2, "N", "They were very poor, and their only treasure was Daisy, their kind old cow."),
    (3, "MUM", "Oh, Jack. The cupboard is empty. We must sell Daisy."),
    (4, "JACK", "Don't be sad, Daisy. I'll find you a kind new home."),
    (5, "N", "So Jack set off for the market, leading Daisy down the long country road."),
    (6, "N", "On the way, he met a funny little old man with a very long white beard."),
    (7, "BEANMAN", "What a fine cow! I'll swap her for five magic beans!"),
    (8, "JACK", "Magic beans? Wow! It's a deal!"),
    (9, "MUM", "Beans?! You swapped our Daisy for a handful of beans?"),
    (10, "N", "Mum threw the beans out of the window, and Jack went to bed with a rumbling tummy."),
    (11, "N", "But that night, under the silver moon, something magical began to grow..."),
    # act 2: up the beanstalk
    (12, "N", "In the morning, a gigantic beanstalk stretched all the way up into the clouds!"),
    (13, "JACK", "Wow! I'm going to see what's at the top!"),
    (14, "N", "Up, up, up he climbed, past the birds and into the sky."),
    (15, "N", "At the top, Jack found a land of fluffy clouds, and an enormous castle."),
    (16, "N", "He knocked on the giant door, and a giant lady with a kind face peeked out."),
    (17, "MRSG", "A little boy! Quick, hide! My husband is coming!"),
    (18, "N", "Jack hid in the cupboard just in time. Boom! Boom! Boom!"),
    (19, "GIANT", "Fee-fi-fo-fum! I smell somebody small!"),
    (20, "MRSG", "Nonsense, dear! That's just your apple pie!"),
    # act 3: the hen that lays golden eggs
    (21, "N", "The giant gobbled up his pie, and then he called for his hen."),
    (22, "GIANT", "Lay, little hen! Lay!"),
    (23, "N", "Plink! The hen laid a shiny egg of solid gold!"),
    (24, "N", "Then the giant began to snore so loudly that the whole castle shook."),
    (25, "N", "Jack peeked out of the cupboard, and his eyes grew wide. He knew that hen!"),
    (26, "JACK", "That's Goldie! The giant took her from Grandpa's farm long ago!"),
    (27, "JACK", "Shh, Goldie. Let's go home."),
    (28, "N", "Jack climbed all the way down, with Goldie tucked safely under his arm."),
    (29, "MUM", "A golden egg! Oh, Jack, we'll never be hungry again!"),
    (30, "N", "Every morning, Goldie laid a golden egg, and Mum began to smile again."),
    # act 4: the singing harp
    (31, "MUM", "If only we had Grandpa's singing harp. The giant took that, too."),
    (32, "JACK", "Then I'll bring it home, Mum. I promise!"),
    (33, "N", "So up the beanstalk Jack climbed once more, all the way to the castle."),
    (34, "N", "On the giant's table sat a little golden harp with a sweet, smiling face."),
    (35, "GIANT", "Sing, harp! Sing me to sleep!"),
    (36, "N", "The harp sang so sweetly that the giant was soon snoring again."),
    (37, "N", "Jack tiptoed out and lifted the harp off the table, very, very gently."),
    (38, "HARP", "Oh! Who's there? Help! Help!"),
    # act 5: the great chase
    (39, "GIANT", "What?! Come back here, you little rascal!"),
    (40, "N", "Jack ran across the clouds as fast as his legs could carry him!"),
    (41, "N", "Down the beanstalk he slid, and the giant came climbing after him!"),
    (42, "JACK", "Mum! Mum! Quick, bring the axe!"),
    (43, "N", "Chop! Chop! Chop! The beanstalk began to wobble and sway."),
    (44, "N", "The giant scrambled back up to his cloud, just in time!"),
    (45, "N", "And with a great big crash, the beanstalk fell across the empty meadow."),
    (46, "GIANT", "Grumble, grumble! My hen! My harp!"),
    (47, "MRSG", "That serves you right, Grumbleton! They were never yours!"),
    # act 6: home again
    (48, "N", "With one golden egg, Jack bought Daisy back, and brought her home again."),
    (49, "JACK", "Welcome home, Daisy! We'll never sell you again!"),
    (50, "N", "And every evening, the harp sang, as Jack, Mum and Daisy watched the sun go down."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "jack": ("Jack, a 10-year-old cartoon boy with messy red hair, freckles, a patched green jacket, brown trousers "
             "with a patch on one knee and scuffed brown boots, standing with a big brave grin."),
    "mum": ("Jack's Mum, a kind slim cartoon woman with brown hair in a bun, a faded blue dress, a white apron and "
            "a knitted brown shawl, standing with a gentle smile."),
    "daisy": ("Daisy, a gentle old cartoon cow, white with big brown spots, a little brass bell on a leather collar, "
              "big friendly eyes and long eyelashes, standing on four legs, no clothes."),
    "beanman": ("The Bean Man, a funny little old cartoon man with a very long white beard down to his knees, a "
                "round red nose, a tall floppy brown hat covered in little pockets and a long patched purple coat, "
                "standing."),
    "giant": ("Grumbleton the giant, a huge grumpy cartoon giant with a big shaggy brown beard, bushy eyebrows, a big "
              "round nose, a brown leather waistcoat over a baggy cream shirt, patched brown trousers and enormous "
              "boots, standing."),
    "mrsg": ("Mrs. Grumbleton, a tall plump cartoon giant lady with a kind round face, rosy cheeks, curly grey hair "
             "in a bun, a green dress and a big white apron, standing."),
    "goldie": ("Goldie, a plump cartoon hen with shiny golden-yellow feathers, a red comb and a little orange beak, "
               "standing, no clothes."),
    "harp": ("a little golden harp with a sweet smiling cartoon face carved at the top of its frame, big friendly "
             "eyes, shiny golden strings, standing on a small round base."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "jack": ("Jack, a 10-year-old cartoon boy with messy red hair, freckles, a patched green jacket, brown trousers "
             "and brown boots"),
    "mum": "Jack's Mum, a kind slim cartoon woman with brown hair in a bun, a faded blue dress and a white apron",
    "daisy": "Daisy, a gentle old cartoon cow, white with big brown spots and a little brass bell on her collar",
    "beanman": ("the Bean Man, a funny little old cartoon man with a very long white beard, a tall floppy brown hat "
                "covered in pockets and a long purple coat"),
    "giant": ("Grumbleton, a huge grumpy cartoon giant with a big shaggy brown beard, a brown leather waistcoat over "
              "a cream shirt and enormous boots"),
    "mrsg": ("Mrs. Grumbleton, a tall plump cartoon giant lady with a kind round face, curly grey hair in a bun, a "
             "green dress and a white apron"),
    "goldie": "Goldie, a plump cartoon hen with shiny golden-yellow feathers and a red comb, no clothes",
    "harp": "a little golden harp with a sweet smiling cartoon face at the top of its frame and golden strings",
}
_SHORTD = {"jack": "Jack, the boy with messy red hair and a green jacket", "mum": "Mum in her blue dress and white apron",
           "daisy": "Daisy, the white cow with brown spots", "beanman": "the little old Bean Man with the long white beard",
           "giant": "Grumbleton the bearded giant", "mrsg": "Mrs. Grumbleton the giant lady in the green dress",
           "goldie": "Goldie the golden hen", "harp": "the little golden harp with a face"}
_NUM = {2: "two", 3: "three", 4: "four"}


def keep(*who, extra=""):
    """exact-count retention for a shot with several characters"""
    names = [_SHORTD[c] for c in who]
    listed = ", ".join(names[:-1]) + " and " + names[-1]
    return (f"Keep everyone the same for the whole clip: exactly {_NUM[len(who)]} main characters, each appearing "
            f"once: {listed}. Never a copy of anyone.{extra}")


def alone(c, extra=""):
    return f"{_SHORTD[c][0].upper() + _SHORTD[c][1:]} is the only character in the shot, and appears once.{extra}"


EMPTY = ("There are no characters in this shot, only the place itself. Keep the place, light and colours the same "
         "for the whole clip.")
NOBODY = " From the very first frame to the last, nobody else comes into the shot."
ONE_JACK = " Exactly one boy in the whole shot."
ONE_HEN = " Exactly one hen in the whole shot."
LOC = {
    "cottage": ("a tiny thatched cottage with a crooked chimney, a little vegetable garden and a wooden fence at the "
                "edge of a green valley, soft morning sun"),
    "kitchen": "the cottage's small kitchen with a wooden table, a little window and a stone fireplace",
    "road": "a winding country road between green hedges and fields, a big oak tree by the roadside, sunny day",
    "attic": "Jack's tiny attic bedroom with a little bed under a sloping roof and a round window, moonlight",
    "garden": "the cottage garden at night under a big silver moon",
    "beanstalk": "a gigantic green beanstalk with huge leaves, twisting up from the cottage garden into the clouds",
    "clouds": "a land of fluffy white clouds high in the sky, golden sunshine, an enormous grey stone castle",
    "castle": ("the giant's enormous castle kitchen where everything is huge: a gigantic wooden table, a giant "
               "fireplace and a huge cupboard"),
    "meadow": "a wide green meadow beside the cottage, under a clear blue sky",
    "sunset": "the cottage garden at sunset, orange and pink sky over the green valley",
}
SHOT = "[Shot 1 | 0.0-8.0s] "


def part(who, summary, shot, sound, cues=None, lead=1.4, **kw):
    p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    return p


def say(n, who, summary, shot, sound, lead=1.4, **kw):
    """a part where the speaker of part n says its one line; {q} in the shot becomes the quoted line"""
    sp = [w for p, w, t in LINES if p == n and w != "N"][0].lower()
    return part(who, summary, shot.replace("{q}", q(n)), sound, cues=[f"p{n:02d}_1_{sp}.wav"], lead=lead, **kw)


COUNTRY, CASTLE, SKY = "countryside ambience", "castle ambience", "sky ambience"

PARTS = {
    # ---------------- act 1: five magic beans ----------------
    1: part([], f"Opening: {LOC['cottage']}.",
            "Wide establishing shot, slow push-in across the green valley towards the tiny thatched cottage with a "
            "crooked chimney and a little vegetable garden, a thin curl of smoke rising, birds flying past.",
            "birds, gentle breeze, a distant cowbell", retention=EMPTY),
    2: part(["jack", "daisy"], f"Beside {LOC['cottage']}, Jack strokes Daisy the cow.",
            "Medium side view by the wooden fence. Jack on the left gently strokes the nose of Daisy the cow on the "
            "right; Daisy nuzzles his hand and her little brass bell jingles.", "cowbell, a soft moo, birds",
            retention=keep("jack", "daisy")),
    3: say(3, ["mum", "jack"], f"In {LOC['kitchen']}, Mum shows Jack the empty cupboard.",
           "Medium side two-shot. Behind them, a tall wooden cupboard stands against the back wall with its two doors "
           "already wide open from the very first frame, showing bare empty shelves. Mum on the left points at the "
           "empty shelves and sighs; Jack on the right looks at them with a sad face. [{c1}] Mum says softly: {q}",
           COUNTRY, lead=1.0, seed=4003,
           retention=keep("mum", "jack", extra=" The cupboard stays still against the back wall and never moves.")),
    4: say(4, ["jack", "daisy"], f"By {LOC['cottage']}, Jack hugs Daisy goodbye.",
           "Medium side view at the cottage gate. Jack on the left wraps his arms around Daisy's neck in a big hug; "
           "Daisy on the right blinks her long eyelashes. [{c1}] Jack says bravely: {q}", COUNTRY, lead=1.2,
           retention=keep("jack", "daisy")),
    5: part(["jack", "daisy"], f"On {LOC['road']}, Jack leads Daisy.",
            "Wide side view of the winding country road. Jack walks from left to right holding a rope, and Daisy the "
            "cow plods along beside him, her little bell swinging, both seen from the side.",
            "footsteps, a cowbell, birds", retention=keep("jack", "daisy")),
    6: part(["jack", "daisy", "beanman"], f"On {LOC['road']}, Jack meets the Bean Man.",
            "Medium wide side view under the big oak tree. From left to right: Jack holding Daisy's rope, Daisy the "
            "cow, and the funny little old Bean Man with his very long white beard, who is already standing under "
            "the tree from the very first frame; he tips his floppy hat full of pockets and grins.",
            "birds, a curious hum, a cowbell", retention=keep("jack", "daisy", "beanman", extra=NOBODY)),
    7: say(7, ["beanman", "jack"], f"On {LOC['road']}, the Bean Man offers five magic beans.",
           "Medium side two-shot. The little old Bean Man on the left holds out five shiny speckled beans on his open "
           "palm, towards the camera; Jack on the right leans in, eyes wide. [{c1}] The Bean Man says: {q}", COUNTRY,
           lead=1.0, retention=keep("beanman", "jack")),
    8: say(8, ["jack"], f"On {LOC['road']}, Jack takes the beans.",
           "Medium close-up. Jack holds five shiny speckled beans on his open palm, towards the camera, and grins "
           "from ear to ear. [{c1}] He says excitedly: {q}", COUNTRY, lead=1.2, retention=alone("jack")),
    9: say(9, ["mum", "jack"], f"In {LOC['kitchen']}, Mum is cross about the beans.",
           "Medium side two-shot. Mum on the left puts her hands on her hips and stares at the beans in Jack's open "
           "hand; Jack on the right gives a sheepish smile. [{c1}] Mum says crossly: {q}", COUNTRY, lead=1.0,
           retention=keep("mum", "jack")),
    10: part(["mum"], f"In {LOC['kitchen']} at dusk, Mum throws the beans out of the window.",
             "Medium shot. Mum opens the little kitchen window and tosses a handful of beans out into the dark garden "
             "with a huff, then closes the shutters.", "a huff, beans pattering, shutters closing",
             retention=alone("mum", extra=NOBODY)),
    11: part([], f"In {LOC['garden']}, the magic beans begin to grow.",
             "Close-up low to the ground in the moonlit garden. A tiny green shoot glows softly and pops up out of "
             "the earth, curling and twisting upwards, growing bigger and bigger, sparkles drifting around it.",
             "magical twinkling, crickets", retention=EMPTY + NOBODY),
    # ---------------- act 2: up the beanstalk ----------------
    12: part([], f"Morning: {LOC['beanstalk']}.",
             "Wide low-angle shot from the cottage garden looking up: a gigantic green beanstalk with huge leaves "
             "twists up past the thatched roof and disappears into the clouds, morning sun shining through the "
             "leaves.", "birds, rustling giant leaves, a magical shimmer", retention=EMPTY + NOBODY),
    13: say(13, ["jack"], f"At the bottom of {LOC['beanstalk']}, Jack decides to climb.",
            "Medium shot. Jack stands at the foot of the gigantic beanstalk, tilts his head back to look up, then "
            "rolls up his sleeves with a big brave grin. [{c1}] He says: {q}", COUNTRY, lead=1.2,
            retention=alone("jack")),
    14: part(["jack"], f"Jack climbs {LOC['beanstalk']}.",
             "Medium side view. Jack climbs up the thick green beanstalk hand over hand, past huge leaves, as a flock "
             "of little birds flies past him; far below, the tiny cottage gets smaller and smaller.",
             "wind, birds, rustling leaves", retention=alone("jack", extra=ONE_JACK)),
    15: part(["jack"], f"Jack arrives in {LOC['clouds']}.",
             "Wide shot. Jack stands on a fluffy white cloud on the left of the frame, seen from the side, and stares "
             "in wonder at an enormous grey stone castle far away on the right, golden sunshine all around.",
             "soft wind, a magical shimmer", retention=alone("jack", extra=ONE_JACK + NOBODY)),
    16: part(["jack", "mrsg"], f"At the giant castle door, Mrs. Grumbleton peeks out.",
             "Wide low-angle side view at the castle's gigantic wooden door. Tiny Jack stands on the doorstep on the "
             "left, no bigger than her shoe; on the right, the giant lady Mrs. Grumbleton opens the huge door and "
             "bends down to look at him with a surprised, kind smile.", "a creaking giant door, wind",
             retention=keep("jack", "mrsg", extra=" Jack is tiny and she is a giant, many times taller than him.")),
    17: say(17, ["mrsg"], f"In {LOC['castle']}, Mrs. Grumbleton tells Jack to hide.",
            "Medium shot. The giant lady Mrs. Grumbleton looks down at the floor, flaps her big white apron in a "
            "fluster and points to the huge cupboard. [{c1}] She whispers urgently: {q}", CASTLE, lead=1.0,
            retention=alone("mrsg", extra=NOBODY)),
    18: part(["jack"], f"In {LOC['castle']}, Jack hides in the huge cupboard.",
             "Medium close-up inside the huge cupboard. A wide warm beam of firelight shines in through the gap of the "
             "half-open cupboard door and lights up Jack's face and green jacket clearly as he crouches beside a giant "
             "cup and peeks out, wide-eyed; the giant cup next to him rattles with every booming footstep. Jack stays "
             "inside the cupboard and the door never opens wider.", "boom, boom, boom, rattling cups", seed=4018,
             retention=alone("jack", extra=" Jack's face is clearly lit and visible for the whole clip." + NOBODY)),
    19: say(19, ["giant"], f"In {LOC['castle']}, the giant stomps in, sniffing.",
            "Medium shot. Grumbleton the giant stomps in with his enormous boots, stops, and sniffs the air loudly "
            "with his big round nose, his shaggy beard twitching. [{c1}] He booms: {q}", CASTLE, lead=1.0,
            retention=alone("giant", extra=NOBODY)),
    20: say(20, ["giant", "mrsg"], f"In {LOC['castle']}, Mrs. Grumbleton serves an apple pie.",
            "Medium side two-shot at the gigantic table. Grumbleton sits on the left; Mrs. Grumbleton on the right "
            "puts a huge steaming apple pie down in front of him and pats his shoulder. [{c1}] She says sweetly: {q}",
            CASTLE, lead=1.2, retention=keep("giant", "mrsg")),
    # ---------------- act 3: the hen that lays golden eggs ----------------
    21: part(["giant"], f"In {LOC['castle']}, the giant gobbles his pie.",
             "Medium shot. Grumbleton sits at his gigantic table and gobbles a huge apple pie with a giant spoon, "
             "crumbs flying into his shaggy beard, then wipes his mouth and pats his big tummy.",
             "munching, a big burp, a giggle-worthy grunt", retention=alone("giant", extra=NOBODY)),
    22: say(22, ["giant", "goldie"], f"In {LOC['castle']}, the giant calls for his hen.",
            "Medium side shot at the gigantic table. Grumbleton sits on the left and leans down towards Goldie, the "
            "plump golden hen standing on the table on the right, small next to him. [{c1}] He booms: {q}", CASTLE,
            lead=1.4, retention=keep("giant", "goldie", extra=ONE_HEN)),
    23: part(["goldie"], f"In {LOC['castle']}, Goldie lays a golden egg.",
             "Close-up on the gigantic wooden table. Goldie the golden hen fluffs up her feathers, wiggles, and "
             "stands up proudly: underneath her sits a shiny egg of solid gold that sparkles in the firelight.",
             "a proud cluck, a magical plink", retention=alone("goldie", extra=NOBODY)),
    24: part(["giant"], f"In {LOC['castle']}, the giant falls asleep snoring.",
             "Medium shot. Grumbleton slumps back in his huge chair, fast asleep with his mouth wide open, snoring so "
             "loudly that his beard flutters and the plates on the table rattle.", "huge snores, rattling plates",
             retention=alone("giant", extra=NOBODY)),
    25: part(["jack"], f"In {LOC['castle']}, Jack peeks out of the cupboard.",
             "Medium close-up. Jack pushes the huge cupboard door open a little, peeks out, and his eyes grow wide "
             "with surprise as he spots something across the room.", "distant snores, a gasp",
             retention=alone("jack", extra=NOBODY)),
    26: say(26, ["jack", "goldie"], f"In {LOC['castle']}, Jack recognises Goldie.",
            "Medium side two-shot on the gigantic table top. Jack, who has climbed up onto the table, kneels on the "
            "left beside Goldie the golden hen on the right and strokes her feathers. [{c1}] He whispers: {q}",
            CASTLE, lead=1.0, retention=keep("jack", "goldie", extra=ONE_HEN + NOBODY)),
    27: say(27, ["jack", "goldie"], f"In {LOC['castle']}, Jack tiptoes away with Goldie.",
            "Medium side view. Jack tiptoes from left to right across the giant stone floor, holding Goldie the "
            "golden hen in his arms, one finger to his lips. [{c1}] He whispers: {q}", CASTLE, lead=1.2,
            retention=keep("jack", "goldie", extra=ONE_HEN + NOBODY)),
    28: part(["jack", "goldie"], f"Jack climbs down {LOC['beanstalk']} with Goldie.",
             "Medium side view. Jack climbs down the thick green beanstalk with Goldie the golden hen tucked safely "
             "under one arm, past huge leaves, the cottage roof getting closer below.", "wind, rustling leaves, a cluck",
             retention=keep("jack", "goldie", extra=ONE_JACK + ONE_HEN)),
    29: say(29, ["mum"], f"In {LOC['kitchen']}, Mum holds a golden egg.",
            "Medium close-up. Mum holds a shiny golden egg up in both hands, her eyes shining with happy tears, "
            "golden light on her face. [{c1}] She says: {q}", COUNTRY, lead=1.0, retention=alone("mum")),
    30: part(["mum", "goldie"], f"In {LOC['cottage']} garden, Mum feeds Goldie.",
             "Medium side view in the sunny cottage garden. Mum on the left scatters corn from her apron and smiles; "
             "Goldie the golden hen on the right pecks happily, a golden egg sparkling in the straw beside her.",
             "happy clucks, birds", retention=keep("mum", "goldie", extra=ONE_HEN)),
    # ---------------- act 4: the singing harp ----------------
    31: say(31, ["mum", "jack"], f"In {LOC['kitchen']} by the fire, Mum remembers the harp.",
            "Medium side two-shot by the fireplace. Mum sits on the left in a wooden chair, gazing into the fire with "
            "a sad little smile; Jack sits on a stool on the right, listening. [{c1}] Mum says softly: {q}", COUNTRY,
            lead=1.0, retention=keep("mum", "jack")),
    32: say(32, ["jack"], f"In {LOC['kitchen']}, Jack makes a promise.",
            "Medium close-up. Jack jumps up from his stool, puts his fists on his hips, lifts his chin and nods "
            "bravely with a big confident grin. [{c1}] He says proudly: {q}", COUNTRY, lead=1.4, seed=4032,
            retention=alone("jack", extra=" Jack keeps a brave, happy, determined face for the whole clip and never "
                                         "looks worried.")),
    33: part(["jack"], f"Jack climbs {LOC['beanstalk']} again.",
             "Wide side view. Jack climbs high up the gigantic beanstalk once more, hand over hand, into the soft "
             "white clouds, the sun shining behind him.", "wind, rustling leaves", retention=alone("jack", extra=ONE_JACK)),
    34: part(["harp"], f"In {LOC['castle']}, the little golden harp sits on the table.",
             "Close-up on the gigantic wooden table. The little golden harp with a sweet smiling face stands on its "
             "round base; it opens its eyes, and its golden strings shimmer and play by themselves.",
             "a gentle magical harp melody", retention=alone("harp", extra=NOBODY)),
    35: say(35, ["giant", "harp"], f"In {LOC['castle']}, the giant asks the harp to sing.",
            "Medium side shot. Grumbleton sits in his huge chair on the left and yawns a giant yawn; the little "
            "golden harp stands on the table on the right, small next to him. [{c1}] He says sleepily: {q}", CASTLE,
            lead=1.4, retention=keep("giant", "harp")),
    36: part(["giant"], f"In {LOC['castle']}, the giant falls asleep to the harp's song.",
             "Medium shot. Grumbleton's eyelids droop, his head nods, and he falls fast asleep in his huge chair with "
             "a peaceful smile, gently snoring as soft music floats through the air.", "soft harp music, gentle snores",
             retention=alone("giant", extra=NOBODY)),
    37: part(["jack", "harp"], f"In {LOC['castle']}, Jack lifts the harp.",
             "Medium side shot on the gigantic table top. Jack on the left reaches out and very gently lifts the "
             "little golden harp into his arms, holding his breath.", "distant snores, a soft harp note",
             retention=keep("jack", "harp", extra=NOBODY)),
    38: say(38, ["jack", "harp"], f"In {LOC['castle']}, the startled harp cries out.",
            "Medium close-up. Jack holds the little golden harp in his arms; the harp's face opens its eyes in "
            "surprise and its golden strings twang, and Jack winces. [{c1}] The harp cries out: {q}", CASTLE, lead=1.2,
            retention=keep("jack", "harp", extra=NOBODY)),
    # ---------------- act 5: the great chase ----------------
    39: say(39, ["giant"], f"In {LOC['castle']}, the giant wakes up.",
            "Medium shot. Grumbleton jumps up out of his huge chair, wide awake, his shaggy beard bristling, and "
            "shakes his big fist. [{c1}] He roars: {q}", CASTLE, lead=1.0, retention=alone("giant", extra=NOBODY)),
    40: part(["jack", "harp"], f"Jack runs across {LOC['clouds']}.",
             "Wide side view. Jack runs from left to right across the fluffy white clouds as fast as he can, hugging "
             "the little golden harp to his chest, puffs of cloud flying up behind his boots.",
             "running footsteps, distant giant thuds", retention=keep("jack", "harp", extra=ONE_JACK)),
    41: part(["jack", "giant"], f"On {LOC['beanstalk']}, the giant climbs down after Jack.",
             "Low-angle shot looking straight up the gigantic beanstalk. Jack slides down the stalk near the camera "
             "at the bottom of the frame, holding the harp; far, far above him, the giant's enormous boots and legs "
             "come climbing down out of the clouds, and the whole beanstalk shakes.",
             "creaking stalk, huge thuds, rustling leaves",
             retention=keep("jack", "giant", extra=" Jack is close to the camera; the giant is far above in the "
                                                   "clouds.")),
    42: say(42, ["jack", "harp"], f"Near the bottom of {LOC['beanstalk']}, Jack lands with the harp and calls Mum.",
            "Medium side shot. Jack jumps from the beanstalk onto the grass of the cottage garden on the left, "
            "hugging the little golden harp with a sweet smiling face under one arm, and cups his other hand to "
            "his mouth, shouting towards the cottage door on the right. [{c1}] He shouts: {q}", COUNTRY, lead=0.8,
            seed=4042, retention=keep("jack", "harp", extra=ONE_JACK + " The golden harp stays in his arm.")),
    43: part(["mum"], f"At the foot of {LOC['beanstalk']}, Mum chops the beanstalk.",
             "Medium side view. Mum, with her sleeves rolled up, swings a wood axe at the thick base of the beanstalk: "
             "chop, chop, chop! Green chips fly, and the huge stalk starts to wobble and sway.",
             "chop, chop, chop, a creaking stalk", retention=alone("mum", extra=NOBODY)),
    44: part(["giant"], f"High in the sky, the giant scrambles back to his cloud.",
             "Wide shot high in the sky. Grumbleton clings to the swaying top of the beanstalk, then scrambles back "
             "up onto his fluffy cloud and sits down with a bump, puffing.", "wind, a creak, a big puff",
             retention=alone("giant", extra=NOBODY)),
    45: part([], f"The beanstalk falls across {LOC['meadow']}.",
             "Wide shot. The gigantic green beanstalk slowly topples over and falls across the wide empty meadow with "
             "a great big crash, a cloud of leaves and dust puffing up, birds flying away.",
             "a giant crash, leaves rustling, birds", retention=EMPTY + NOBODY),
    46: say(46, ["giant"], f"On his cloud, the giant grumbles.",
            "Medium shot high up in the open blue sky, with only fluffy clouds around and behind him. Grumbleton "
            "sits on his fluffy white cloud with his arms crossed and a big pouty frown, then shakes one big fist in "
            "the air. The camera stays on him the whole time. [{c1}] He grumbles: {q}", SKY, lead=1.2, seed=4046,
            retention=alone("giant", extra=NOBODY)),
    47: say(47, ["giant", "mrsg"], f"On the cloud, Mrs. Grumbleton tells her husband off.",
            "Medium side two-shot on the fluffy cloud. Grumbleton sits on the left, pouting; Mrs. Grumbleton stands "
            "on the right with her hands on her hips, wagging a finger at him. [{c1}] She says firmly: {q}", SKY,
            lead=1.0, retention=keep("giant", "mrsg")),
    # ---------------- act 6: home again ----------------
    48: part(["jack", "daisy"], f"At {LOC['cottage']}, Jack brings Daisy home.",
             "Wide side view. Jack walks from left to right through the cottage gate, leading Daisy the cow on her "
             "rope, both seen from the side, her little brass bell jingling happily.", "a cowbell, a happy moo, birds",
             retention=keep("jack", "daisy")),
    49: say(49, ["jack", "daisy"], f"At {LOC['cottage']}, Jack hugs Daisy.",
            "Medium side view. Jack on the left hugs Daisy's neck tightly and laughs; Daisy on the right gives a "
            "happy moo and licks his cheek. [{c1}] Jack says: {q}", COUNTRY, lead=1.2,
            retention=keep("jack", "daisy")),
    50: part(["mum", "jack", "daisy"], f"Ending: in {LOC['sunset']}, the family watches the sunset.",
             "Wide side view at sunset. From left to right, Mum sits on a wooden bench, Jack sits beside her with the "
             "little golden harp on his lap playing a soft song, and Daisy the cow stands behind the fence on the "
             "right; they all watch the orange sun go down over the valley.", "soft harp music, crickets, a cowbell",
             retention=keep("mum", "jack", "daisy", extra=" The harp is a small golden object in Jack's lap." + NOBODY)),
}

NARR_AT = {p: 0.8 for p, w, t in LINES if w == "N"}
_BED = {COUNTRY: "country_bed", CASTLE: "castle_bed", SKY: "sky_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "country_bed": (24.0, "field recording of a quiet countryside garden on a sunny day, birdsong, a gentle breeze "
                          "in the leaves, calm continuous ambience"),
    "castle_bed": (24.0, "field recording of a huge stone castle kitchen, a big crackling fireplace, soft echo, "
                         "calm continuous ambience"),
    "sky_bed": (24.0, "field recording of soft wind high on a mountain top, gentle airy whoosh, calm continuous "
                      "ambience"),
}
MUSIC = {
    "theme": (90, "gentle folk children's music, fiddle, acoustic guitar and tin whistle, a poor little cottage, "
                  "hopeful and warm, storybook, instrumental, slow tempo"),
    "magic": (52, "magical wonder children's music, celesta, harp glissandos and soft strings, a beanstalk growing "
                  "up to the sky, storybook, instrumental, medium tempo"),
    "castle": (106, "comic tiptoe suspense children's music, tuba, bassoon, pizzicato strings and timpani, a big "
                    "grumpy giant, storybook comedy, instrumental, medium tempo"),
    "home": (58, "happy bright children's music, acoustic guitar, flute and glockenspiel, golden eggs and joy, "
                 "storybook, instrumental, medium tempo"),
    "harp": (50, "soft lullaby children's music, solo harp and gentle strings, a sleepy giant, storybook, "
                 "instrumental, slow tempo"),
    "chase": (76, "exciting chase children's music, fast strings, brass and drums, running and climbing, storybook "
                  "adventure, instrumental, fast tempo"),
    "happy": (60, "warm happy ending children's music, fiddle, acoustic guitar, harp and strings, family together "
                  "at sunset, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "magic": 11, "castle": 16, "home": 28, "harp": 34, "chase": 39, "happy": 48}

POST = {
    "title": "Jack and the Beanstalk 🌱☁️ | Full Bedtime Story for Kids | Be Brave and Clever",
    "hook": ("Jack and his mum are so poor that they must sell Daisy, their kind old cow. 🐄 But Jack swaps her for "
             "five MAGIC beans, and overnight a giant beanstalk grows all the way up into the clouds! ☁️ At the top "
             "is a castle, a grumpy giant who goes \"Fee-fi-fo-fum!\", a hen that lays golden eggs 🥚 and a little "
             "singing harp, both taken from Jack's grandpa long ago.\n"
             "A long 3D animated fairy tale with read-along English subtitles and a gentle telling: the giant is "
             "loud but nobody gets hurt, and Jack brings Daisy home again."),
    "lesson": "be brave, be clever, and keep your family close.",
    "ages": "5–10",
    "based_on": ('Based on the English fairy tale "Jack and the Beanstalk" (public domain, after Benjamin Tabart\'s '
                 "1807 telling), retold with original characters."),
    "chapters": {1: "Jack, Mum and Daisy", 6: "Five magic beans", 12: "The giant beanstalk",
                 15: "The castle in the clouds", 21: "The hen that lays golden eggs", 31: "The singing harp",
                 39: "The great chase", 48: "Home again"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องแจ็คกับต้นถั่ววิเศษ ข้อคิด: กล้าหาญ ฉลาดคิด และรักครอบครัว"),
    "hashtags": ["jackandthebeanstalk", "bedtimestory", "kidsstory", "fairytale", "giant", "readalong"],
    "tags": ["jack and the beanstalk", "jack and the beanstalk story", "fairy tales for kids", "giant story for kids",
             "golden egg story", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "แจ็คกับต้นถั่ววิเศษ"],
    "thumb": "Jack climbing the giant beanstalk into the clouds (scene 14), big text \"MAGIC BEANSTALK!\"",
    "video": "jack_and_the_beanstalk_tela.mp4",
}
