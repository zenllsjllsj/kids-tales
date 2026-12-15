"""Kids Tales — The Golden Goose, LONG version (~6:48, 50 parts). Brothers Grimm (public domain), original
characters and designs. Slapstick for ages 5–10: the bossy big brothers who won't share get a harmless bonk on the
head; kind Tom shares his dry bread, gets a golden goose, and everyone who tries to pinch a feather (or pull someone
free) gets stuck in a wobbly line. Princess Pearl, who has never laughed, laughs so hard that the magic pops and
everyone comes unstuck; Tom shares the golden feathers with everyone, even his brothers. Outline: outline.md.
Storyboard: storyboard.md.
Changed from Grimm for kids and for tela: no marriage (Tom and Pearl become best friends); the parson and the sexton
are a mayor and a baker; the chain is 5 people (two daughters, mayor, baker, farmer); no jesters or crowds.
tela lessons built in (see jack-beanstalk): empty shots get a "no characters" retention; groups get exact counts and
left-to-right places; two-shots are side views with fixed sides; a character who is "met" is in the shot from frame
1; tiny props sit on an open palm towards the camera; no signs anywhere (H3 writes garbled text on them); the long
stuck line is only shown in wide side views with every person listed in order."""

SHORT = "gg"
TITLE = "The Golden Goose"
SUBTITLE = "a fairy tale by the Brothers Grimm"
MORAL = "Remember: kindness and sharing bring good luck, and laughter is the best gift of all!"
OUT_NAME = "the_golden_goose"

VOICES = {
    "TOM": ("en-US-AndrewNeural", "-6%", "+0Hz", "rubberband=pitch=1.3:formant=shifted"),           # cheerful boy
    "BRAG": ("en-US-GuyNeural", "-6%", "+0Hz", "rubberband=pitch=1.06:formant=preserved"),         # tall, bossy
    "BOAST": ("en-US-EricNeural", "-8%", "+0Hz", "rubberband=pitch=1.1:formant=preserved"),        # short, smug
    "GREYMAN": ("en-US-BrianNeural", "-14%", "+0Hz", "rubberband=pitch=1.2:formant=preserved"),    # tiny magic man
    "MOLLY": ("en-GB-LibbyNeural", "-6%", "+0Hz", "rubberband=pitch=1.08:formant=shifted"),         # older sister
    "POLLY": ("en-GB-MaisieNeural", "-6%", "+0Hz", "anull"),                                       # little sister
    "MAYOR": ("en-GB-RyanNeural", "-10%", "+0Hz", "rubberband=pitch=1.08:formant=preserved"),      # fussy mayor
    "BAKER": ("en-US-ChristopherNeural", "-8%", "+0Hz", "rubberband=pitch=0.94:formant=preserved"),  # jolly baker
    "FARMER": ("en-GB-ThomasNeural", "-14%", "+0Hz", "rubberband=pitch=0.9:formant=preserved"),    # slow old farmer
    "KING": ("en-GB-RyanNeural", "-16%", "+0Hz", "rubberband=pitch=0.86:formant=preserved"),       # big kind king
    "PEARL": ("en-US-AnaNeural", "-6%", "+0Hz", "anull"),                                          # the princess
}
COLOR = {"N": "&H0000D7FF", "TOM": "&H0040D0FF", "BRAG": "&H004060E0", "BOAST": "&H00E0A050",
         "GREYMAN": "&H00C0C0C0", "MOLLY": "&H005050E0", "POLLY": "&H0040E0E0", "MAYOR": "&H00B070D0",
         "BAKER": "&H00F0F0F0", "FARMER": "&H0050B050", "KING": "&H0070A0FF", "PEARL": "&H00D0A0F0"}

LINES = [
    # act 1: the little grey man
    (1, "N", "Once upon a time, at the edge of a deep green forest, lived three brothers."),
    (2, "N", "Brag and Boast were big and bossy, and Tom, the youngest, was small and cheerful."),
    (3, "BRAG", "Out of my way, Tom! I'm taking the big lunch!"),
    (4, "N", "In the forest, a tiny grey man with a long grey beard popped out from behind a tree."),
    (5, "GREYMAN", "Please, could you share a little lunch with a hungry old man?"),
    (6, "BRAG", "Share? No way! Go away!"),
    (7, "N", "Bonk! A pine cone fell right on Brag's head, and he ran home rubbing a big bump."),
    (8, "BOAST", "Ha! My turn now. I'm much cleverer than Brag!"),
    (9, "N", "But Boast wouldn't share either, and bonk! He got a bump on his head, too."),
    (10, "TOM", "I've only got dry bread and water, but I'll do my best!"),
    (11, "N", "When the little grey man came, Tom smiled and shared everything he had."),
    (12, "N", "And poof! The dry bread turned into a sweet cake, and the water into apple juice!"),
    (13, "GREYMAN", "You have a kind heart, Tom. Chop down that old tree!"),
    (14, "N", "Tom swung his little axe. Chop, chop! The old tree cracked open..."),
    (15, "N", "...and sitting inside was a goose with feathers of shining gold!"),
    (16, "TOM", "Hello, Goosey! You're coming with me!"),
    # act 2: the stuck parade
    (17, "N", "Tom tucked the golden goose under his arm and walked to the village inn."),
    (18, "N", "That night, the innkeeper's daughters, Molly and Polly, stared and stared at the goose."),
    (19, "MOLLY", "Just one golden feather. Nobody will ever know!"),
    (20, "N", "Molly touched the goose, and... oh no! Her hand stuck fast!"),
    (21, "POLLY", "I'll pull you free! One, two, three... oh! Now I'm stuck too!"),
    (22, "N", "In the morning, Tom picked up his goose and off he went, not noticing a thing."),
    (23, "N", "So Molly and Polly had to run along behind him. Hop, skip, stumble!"),
    (24, "N", "In the village square, the mayor saw them, and his moustache twitched."),
    (25, "MAYOR", "Girls! Stop this silly game at once!"),
    (26, "N", "He grabbed Polly's sleeve, and boing! The mayor was stuck too!"),
    (27, "N", "The baker came running out of his bakery, waving his rolling pin."),
    (28, "BAKER", "Mayor! What's all this hopping about?"),
    (29, "N", "He tapped the mayor on the back, and boing! Stuck!"),
    (30, "N", "Then an old farmer came along the lane with a basket of carrots."),
    (31, "FARMER", "Hold on, Baker! I'll pull you free!"),
    (32, "N", "Boing! Now five people were stuck in a long, wobbly line behind Tom and his goose!"),
    (33, "N", "Over the hills they went. Hop, skip, stumble!"),
    (34, "N", "And splish, splash, splosh, right through a muddy stream!"),
    (35, "TOM", "Come along, everyone! Isn't it a lovely day for a walk?"),
    # act 3: the princess who never laughed
    (36, "N", "In a palace nearby lived Princess Pearl, who had never laughed, not even once."),
    (37, "KING", "Whoever makes my daughter laugh shall be our friend forever!"),
    (38, "N", "The King told his funniest jokes and pulled his silliest faces, but Pearl did not even smile."),
    (39, "N", "Just then, Tom marched into the palace garden, with his goose and his wobbly line!"),
    (40, "N", "They hopped and wobbled, the baker's hat fell off, and the carrots went flying!"),
    (41, "N", "Pearl's lips twitched. She giggled. Then she laughed and laughed!"),
    (42, "PEARL", "Ha ha ha! That's the funniest thing I've ever seen!"),
    (43, "N", "Her laugh was so happy that the magic broke. Pop! Everyone came unstuck!"),
    (44, "N", "They all tumbled into a big heap, and then they started laughing too!"),
    (45, "KING", "My daughter laughed! Tom, you've made us all so happy!"),
    (46, "PEARL", "Thank you, Tom. Will you be my friend?"),
    (47, "TOM", "Of course! And friends share everything."),
    (48, "N", "So Tom gave a shiny golden feather to everyone, even to Brag and Boast."),
    (49, "BRAG", "Sorry, Tom. Next time, we'll share too!"),
    (50, "N", "And Tom, Pearl and the golden goose stayed the best of friends, laughing every single day."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "tom": ("Tom, a cheerful 11-year-old cartoon boy with a mop of curly blond hair, rosy cheeks, a big floppy "
            "yellow knitted jumper with a patch on one elbow, blue trousers and brown boots, a small cloth bag over "
            "his shoulder, standing with a big friendly smile."),
    "brag": ("Brag, a tall skinny cartoon teenage boy with spiky black hair, a long pointy nose and a bossy smirk, a "
             "red shirt with rolled-up sleeves, black trousers and boots, standing with his arms crossed."),
    "boast": ("Boast, a short round cartoon teenage boy with neat brown hair parted in the middle, chubby cheeks and "
              "a smug grin, a blue waistcoat over a white shirt, brown trousers, standing with his chin up."),
    "greyman": ("the little grey man, a tiny knee-high old cartoon man with a very long grey beard down to his toes, "
                "a pointy grey hood, a grey cloak, a big round nose and twinkly kind eyes, standing."),
    "goose": ("the golden goose, a plump cartoon goose with shining golden feathers, an orange beak, orange webbed "
              "feet and a proud, cheeky smile, standing, no clothes."),
    "molly": ("Molly, a tall cartoon teenage girl with two long black braids, a red dress and a white apron, "
              "standing with a curious grin."),
    "polly": ("Polly, a short little cartoon girl of about 8 with a big bush of curly orange hair tied with a yellow "
              "ribbon, freckles and a yellow dress, standing with a cheeky smile."),
    "mayor": ("the Mayor, a short round cartoon man with a huge curly grey moustache, a tall black top hat, a purple "
              "coat with gold buttons and a gold chain around his neck, standing, looking fussy."),
    "baker": ("the Baker, a big round jolly cartoon man with rosy cheeks, a tall white chef's hat, a white apron "
              "dusted with flour, holding a wooden rolling pin, standing."),
    "farmer": ("the old Farmer, a skinny old cartoon man with a long chin, a wide straw hat, green dungarees and a "
               "basket of orange carrots in his arms, standing."),
    "pearl": ("Princess Pearl, an 11-year-old cartoon princess with long wavy dark brown hair, a little silver "
              "tiara, a pearl necklace and a lavender gown, standing with a serious, unsmiling face."),
    "king": ("the King, a tall jolly cartoon king with a big round tummy, a fluffy white beard, a small gold crown, "
             "a red velvet robe with white fur trim, standing with a kind, worried smile."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "tom": "Tom, an 11-year-old cartoon boy with curly blond hair, a big floppy yellow jumper, blue trousers and brown "
           "boots",
    "brag": "Brag, a tall skinny cartoon teenage boy with spiky black hair, a long pointy nose and a red shirt",
    "boast": ("Boast, a short round cartoon teenage boy with neat brown hair parted in the middle, a blue waistcoat "
              "over a white shirt"),
    "greyman": ("the little grey man, a tiny knee-high old cartoon man with a very long grey beard, a pointy grey "
                "hood and a grey cloak"),
    "goose": "the golden goose, a plump cartoon goose with shining golden feathers and an orange beak, no clothes",
    "molly": "Molly, a tall cartoon teenage girl with two long black braids, a red dress and a white apron",
    "polly": "Polly, a short little cartoon girl with curly orange hair tied with a yellow ribbon and a yellow dress",
    "mayor": ("the Mayor, a short round cartoon man with a huge curly grey moustache, a tall black top hat and a "
              "purple coat"),
    "baker": "the Baker, a big round cartoon man with a tall white chef's hat and a white apron",
    "farmer": "the old Farmer, a skinny old cartoon man with a wide straw hat and green dungarees",
    "pearl": ("Princess Pearl, an 11-year-old cartoon princess with long wavy dark brown hair, a little silver tiara "
              "and a lavender gown"),
    "king": "the King, a tall cartoon king with a round tummy, a fluffy white beard, a small gold crown and a red robe",
}
_SHORTD = {"tom": "Tom, the boy with curly blond hair and a yellow jumper",
           "brag": "Brag, the tall skinny boy in the red shirt",
           "boast": "Boast, the short round boy in the blue waistcoat",
           "greyman": "the tiny grey man with the long grey beard",
           "goose": "the golden goose",
           "molly": "Molly, the tall girl with black braids and a red dress",
           "polly": "Polly, the little girl with curly orange hair and a yellow dress",
           "mayor": "the Mayor in the black top hat",
           "baker": "the Baker in the white chef's hat",
           "farmer": "the old Farmer in the straw hat",
           "pearl": "Princess Pearl in the lavender gown",
           "king": "the King in the red robe"}
_NUM = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven"}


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
ONE_GOOSE = " Exactly one goose in the whole shot."
# the stuck line, left to right, as it walks from left to right (Tom leads on the right)
LINE5 = ("From right to left: Tom at the front holding the golden goose under his arm, then Molly with one hand "
         "stuck to the goose's tail, then Polly holding Molly's apron, then the Mayor holding Polly's sleeve, then "
         "the Baker with his hand on the Mayor's back, and last the old Farmer holding the Baker's apron")
STUCK7 = (" Exactly six people and one goose, in one single-file line, everyone holding on to the person in front. "
          "Nobody lets go and nobody else is in the shot.")
LOC = {
    "home": ("a small wooden cottage with a mossy roof at the edge of a deep green forest, a woodpile and a little "
             "path, soft morning sun"),
    "forest": "a sunny forest clearing with tall pine trees, ferns, mossy logs and an enormous old gnarled tree",
    "inn": ("a cosy village inn's wooden room at night with a crackling fireplace, wooden beams and a big wicker "
            "basket by the fire"),
    "square": "a little village square with cobblestones, flower boxes and a bakery with a striped awning",
    "lane": "a country lane between golden wheat fields, sunny day",
    "hills": "rolling green hills with wildflowers under a bright blue sky",
    "stream": "a shallow muddy stream with stepping stones between green meadows",
    "palace": ("a pretty palace garden with a white marble balcony, rose bushes, a fountain and neat green lawns, "
               "sunny day"),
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


FOREST, VILLAGE, PALACE = "forest ambience", "village ambience", "palace ambience"

PARTS = {
    # ---------------- act 1: the little grey man ----------------
    1: part([], f"Opening: {LOC['home']}.",
            "Wide establishing shot, slow push-in towards the small wooden cottage with a mossy roof at the edge of the "
            "deep green forest, a thin curl of smoke rising from the chimney, birds flying past.",
            "birds, gentle breeze, a woodpecker", retention=EMPTY),
    2: part(["brag", "boast", "tom"], f"In front of {LOC['home']}, the three brothers.",
            "Medium wide side view in front of the cottage. From left to right: tall skinny Brag with his arms "
            "crossed, short round Boast with his chin in the air, and small cheerful Tom, who waves at the camera "
            "with a big smile.", "birds, a cheerful whistle",
            retention=keep("brag", "boast", "tom", extra=" Brag is the tallest, Boast is short and round, Tom is the "
                                                          "smallest." + NOBODY)),
    3: say(3, ["brag", "tom"], f"In front of {LOC['home']}, Brag grabs the big lunch.",
           "Medium side two-shot by the woodpile. Brag on the left, an axe over one shoulder, snatches a big picnic "
           "basket and nudges little Tom on the right aside with his elbow; Tom stumbles a step. [{c1}] Brag says "
           "bossily: {q}", FOREST, lead=1.0, retention=keep("brag", "tom", extra=NOBODY)),
    4: part(["brag", "greyman"], f"In {LOC['forest']}, the little grey man pops out.",
            "Medium wide side view in the forest clearing. Brag stands on the left with his axe and his picnic "
            "basket; on the right, the tiny grey man with the long grey beard, no taller than Brag's knee, pops out "
            "from behind a mossy log and waves.", "a magical twinkle, birds, rustling ferns",
            retention=keep("brag", "greyman", extra=" The grey man is tiny, only knee-high." + NOBODY)),
    5: say(5, ["greyman"], f"In {LOC['forest']}, the little grey man asks to share.",
           "Medium close-up, low camera at his height. The tiny grey man with the long grey beard clasps his little "
           "hands, tilts his head and gives a hopeful, twinkly smile. [{c1}] He asks politely: {q}", FOREST, lead=1.0,
           retention=alone("greyman", extra=NOBODY)),
    6: say(6, ["brag"], f"In {LOC['forest']}, Brag refuses to share.",
           "Medium shot. Brag hugs his big picnic basket to his chest, turns his long nose up and shakes his head "
           "rudely. [{c1}] He snaps: {q}", FOREST, lead=1.2, retention=alone("brag", extra=NOBODY)),
    7: part(["brag"], f"In {LOC['forest']}, a pine cone bonks Brag.",
            "Medium shot. A big pine cone drops from the tree above and bonks Brag on the top of his head with a "
            "comic boing; cartoon stars spin around his head, he rubs a funny round bump and runs off to the left.",
            "a comic bonk, a silly boing, a yelp, running footsteps", retention=alone("brag", extra=NOBODY)),
    8: say(8, ["boast"], f"In front of {LOC['home']}, Boast sets off.",
           "Medium shot. Short round Boast puffs out his chest, swings a big picnic basket onto his arm and "
           "struts off proudly with his chin in the air. [{c1}] He says smugly: {q}", FOREST, lead=1.0,
           retention=alone("boast", extra=NOBODY)),
    9: part(["boast"], f"In {LOC['forest']}, Boast hides his lunch and gets bonked.",
            "Medium shot in the forest clearing. Boast hides his picnic basket behind his back and sticks out his "
            "tongue at someone off screen; a big pine cone drops and bonks him on the head with a comic boing, and "
            "he hops about rubbing a funny round bump.", "a comic bonk, a silly boing, an ouch",
            retention=alone("boast", extra=NOBODY)),
    10: say(10, ["tom"], f"In front of {LOC['home']}, Tom sets off with dry bread.",
            "Medium shot. Little Tom holds a hard crust of dry bread and a small water flask up to the camera, "
            "shrugs with a cheerful grin and slings his little axe over his shoulder. [{c1}] He says brightly: {q}",
            FOREST, lead=1.2, retention=alone("tom", extra=NOBODY)),
    11: part(["tom", "greyman"], f"In {LOC['forest']}, Tom shares his bread.",
             "Medium side two-shot on a mossy log. Tom on the left sits and breaks his crust of bread in half, "
             "handing one piece to the tiny grey man with the long grey beard sitting on the right; both smile.",
             "birds, a soft chuckle", retention=keep("tom", "greyman", extra=NOBODY)),
    12: part(["tom"], f"In {LOC['forest']}, the bread turns into cake.",
             "Close-up. On Tom's open hand, held towards the camera, the dry crust of bread sparkles with golden "
             "magic and turns into a round pink-iced cake; Tom's eyes go wide with delight.",
             "a magical poof, twinkling sparkles, a happy gasp", retention=alone("tom", extra=NOBODY)),
    13: say(13, ["greyman", "tom"], f"In {LOC['forest']}, the grey man points to the old tree.",
            "Medium side two-shot. The tiny grey man on the left points his little finger at the enormous old "
            "gnarled tree behind them and winks; Tom on the right turns to look at it, surprised. [{c1}] The grey man "
            "says: {q}", FOREST, lead=1.0, retention=keep("greyman", "tom", extra=NOBODY)),
    14: part(["tom"], f"In {LOC['forest']}, Tom chops the old tree.",
             "Medium side view. Tom swings his little axe at the enormous old gnarled tree: chop, chop! Wood chips "
             "fly, and a glowing golden crack opens down the middle of the trunk.",
             "chop, chop, a creak, a magical shimmer", retention=alone("tom", extra=NOBODY)),
    15: part(["goose"], f"In {LOC['forest']}, the golden goose sits inside the tree.",
             "Close-up inside the cracked-open hollow of the old tree. The plump golden goose sits in a nest of moss, "
             "her shining golden feathers glittering in a beam of sunlight; she blinks and gives a proud, cheeky "
             "smile.", "a magical shimmer, a soft honk", retention=alone("goose", extra=NOBODY)),
    16: say(16, ["tom", "goose"], f"In {LOC['forest']}, Tom picks up the golden goose.",
            "Medium shot. Tom lifts the plump golden goose out of the tree into his arms and hugs her; the goose "
            "gives a happy little honk. [{c1}] Tom says happily: {q}", FOREST, lead=1.2,
            retention=keep("tom", "goose", extra=ONE_GOOSE + NOBODY)),
    # ---------------- act 2: the stuck parade ----------------
    17: part(["tom", "goose"], f"Tom walks to {LOC['inn']}.",
             "Wide side view at dusk. Tom walks from left to right along a little path towards a cosy village inn "
             "with glowing windows, the golden goose tucked under his arm, her feathers shining.",
             "footsteps, evening crickets, a soft honk", retention=keep("tom", "goose", extra=ONE_GOOSE + NOBODY)),
    18: part(["molly", "polly", "goose"], f"In {LOC['inn']}, Molly and Polly stare at the goose.",
             "Medium side view. On the left, tall Molly and little Polly peek out from behind a wooden beam with "
             "huge eyes; on the right, the golden goose sleeps in the big wicker basket by the fire, her feathers "
             "glittering.", "a crackling fire, a soft goose snore, a giggle",
             retention=keep("molly", "polly", "goose", extra=ONE_GOOSE + NOBODY)),
    19: say(19, ["molly", "goose"], f"In {LOC['inn']}, Molly reaches for a feather.",
            "Medium side two-shot by the fire. Molly on the left tiptoes towards the sleeping golden goose in the "
            "wicker basket on the right and reaches out one hand, grinning. [{c1}] She whispers: {q}", VILLAGE,
            lead=1.0, retention=keep("molly", "goose", extra=ONE_GOOSE + NOBODY)),
    20: part(["molly", "goose"], f"In {LOC['inn']}, Molly's hand sticks to the goose.",
             "Medium close-up. Molly's hand touches the goose's golden tail feathers with a magical sparkle and "
             "sticks fast; she tugs and tugs, but her hand will not come off, and her eyes go wide.",
             "a magical sticky sparkle, a comic boing, a gasp",
             retention=keep("molly", "goose", extra=ONE_GOOSE + NOBODY)),
    21: say(21, ["polly", "molly"], f"In {LOC['inn']}, Polly tries to pull Molly free.",
            "Medium side two-shot. Little Polly on the left grabs her sister Molly's apron strings with both hands "
            "and pulls hard; Molly on the right is stuck, leaning towards the basket. [{c1}] Polly says: {q}", VILLAGE,
            lead=0.8, retention=keep("polly", "molly", extra=NOBODY)),
    22: part(["tom", "goose", "molly", "polly"], f"Morning at {LOC['inn']}: Tom sets off.",
             "Wide side view at the inn door in the morning sun. From right to left: Tom walks out to the right "
             "whistling, the golden goose under his arm; Molly is stuck to the goose's tail and stumbles after him, "
             "and Polly is stuck holding Molly's apron. Tom does not look back.",
             "a cheerful whistle, stumbling footsteps, a honk",
             retention=keep("tom", "goose", "molly", "polly", extra=ONE_GOOSE + NOBODY)),
    23: part(["tom", "goose", "molly", "polly"], f"On {LOC['lane']}, the girls run along behind Tom.",
             "Wide side view of ONE line of exactly three people walking from left to right. In the line, from right to left: "
             "Tom in front on the right with the golden goose under his arm, tall Molly in the middle holding the "
             "goose's tail feather, and one little Polly at the back on the left holding Molly's apron. They hop, "
             "skip and stumble along together. Only one little girl with orange hair in the whole shot.",
             "comic hopping, stumbling footsteps, a honk",
             retention=keep("tom", "goose", "molly", "polly", extra=ONE_GOOSE + NOBODY)),
    24: part(["mayor"], f"In {LOC['square']}, the Mayor frowns.",
             "Medium shot. The short round Mayor in his tall black top hat stands in the village square, folds his "
             "arms and frowns; his huge curly grey moustache twitches from side to side.",
             "a cross harrumph, distant hopping", retention=alone("mayor", extra=NOBODY)),
    25: say(25, ["mayor"], f"In {LOC['square']}, the Mayor tells the girls to stop.",
            "Medium close-up. The Mayor wags his finger at someone off screen to the right, his top hat wobbling and "
            "his moustache bristling. [{c1}] He says crossly: {q}", VILLAGE, lead=1.0,
            retention=alone("mayor", extra=NOBODY)),
    26: part(["mayor", "polly"], f"In {LOC['square']}, the Mayor gets stuck to Polly.",
             "Medium side two-shot. The Mayor on the left grabs little Polly's yellow sleeve on the right and tugs; "
             "a magical sparkle flashes, and his hand sticks fast. He pulls and pulls, and his top hat pops up in "
             "surprise.", "a magical boing, a comic yelp", retention=keep("mayor", "polly", extra=NOBODY)),
    27: part(["baker"], f"In {LOC['square']}, the Baker comes running out.",
             "Medium wide shot. The big round Baker in his tall white chef's hat runs out of his bakery door, waving "
             "his wooden rolling pin, puffs of flour flying from his apron.",
             "a shop bell, running footsteps, a puff", retention=alone("baker", extra=NOBODY)),
    28: say(28, ["baker"], f"In {LOC['square']}, the Baker calls to the Mayor.",
            "Medium close-up. The Baker scratches his head with his rolling pin, puzzled, flour on his rosy cheeks. "
            "[{c1}] He calls out: {q}", VILLAGE, lead=1.0, retention=alone("baker", extra=NOBODY)),
    29: part(["baker", "mayor"], f"In {LOC['square']}, the Baker gets stuck to the Mayor.",
             "Medium side two-shot. The Baker on the left taps the Mayor on the back; a magical sparkle flashes and "
             "the Baker's hand sticks fast to the Mayor's purple coat. Both stare at the stuck hand, mouths open.",
             "a magical boing, two gasps", retention=keep("baker", "mayor", extra=NOBODY)),
    30: part(["farmer"], f"On {LOC['lane']}, the old Farmer comes along.",
             "Medium wide side view. The skinny old Farmer in his wide straw hat strolls slowly along the lane from "
             "left to right, carrying a basket of orange carrots, humming.",
             "slow footsteps, humming, birds", retention=alone("farmer", extra=NOBODY)),
    31: say(31, ["farmer", "baker"], f"On {LOC['lane']}, the Farmer tries to help the Baker.",
            "Medium side two-shot. The old Farmer on the left puts down his basket of carrots and grabs the Baker's "
            "apron with both hands; the Baker on the right looks back at him hopefully. [{c1}] The Farmer says: {q}",
            VILLAGE, lead=1.0, retention=keep("farmer", "baker", extra=NOBODY)),
    32: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"],
             f"On {LOC['lane']}, the long wobbly line.",
             "Wide side view from far away, everyone small in the frame. A long wobbly single-file line walks from "
             f"left to right along the lane. {LINE5}. A sparkle flashes on the Farmer's hands.",
             "a magical boing, comic footsteps, a honk", retention=STUCK7),
    33: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"], f"Over {LOC['hills']}.",
             "Wide side view from far away, everyone small in the frame, a long wobbly single-file line hopping and "
             f"stumbling from left to right over a green hill. {LINE5}.", "comic hopping, bouncy footsteps, a honk",
             retention=STUCK7),
    34: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"], f"Through {LOC['stream']}.",
             "Wide side view from far away, everyone small in the frame, a long wobbly single-file line splashing "
             f"from left to right through the shallow muddy stream, mud splashing up. {LINE5}.",
             "splish, splash, splosh, comic squelches", retention=STUCK7),
    35: say(35, ["tom", "goose"], f"On {LOC['hills']}, Tom has not noticed a thing.",
            "Medium close-up. Tom strolls along happily with the golden goose under his arm, looking straight ahead "
            "at the sunny hills, never looking back. [{c1}] He says cheerfully: {q}", VILLAGE, lead=1.2,
            retention=keep("tom", "goose", extra=ONE_GOOSE + " Only Tom and the goose are in the frame.")),
    # ---------------- act 3: the princess who never laughed ----------------
    36: part(["pearl"], f"At {LOC['palace']}, Princess Pearl on her balcony.",
             "Medium shot. Princess Pearl sits on the white marble balcony with her chin in her hands, looking down "
             "at the garden with a serious, unsmiling face; a little bird lands next to her and she does not even "
             "notice.", "a fountain, a little bird, a soft sigh", retention=alone("pearl", extra=NOBODY)),
    37: say(37, ["king"], f"At {LOC['palace']}, the King makes a promise.",
            "Medium shot on the palace steps. The tall King in his red robe spreads his arms wide and calls out to "
            "the garden with a hopeful, worried smile, his small gold crown glinting. [{c1}] He announces: {q}",
            PALACE, lead=1.0, retention=alone("king", extra=NOBODY)),
    38: part(["king", "pearl"], f"At {LOC['palace']}, the King pulls silly faces.",
             "Medium side two-shot on the balcony. The King on the left puffs his cheeks, wiggles his fingers by his "
             "ears and crosses his eyes; Princess Pearl on the right just stares at him, not smiling at all.",
             "a silly raspberry, a fountain, a sigh", retention=keep("king", "pearl", extra=NOBODY)),
    39: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"],
             f"The line marches into {LOC['palace']}.",
             "Wide side view from far away, everyone small in the frame, a long muddy single-file line marching "
             f"from left to right across the palace lawn past the fountain. {LINE5}.",
             "comic marching footsteps, a honk, a fountain", retention=STUCK7),
    40: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"],
             f"In {LOC['palace']}, the line wobbles and the carrots fly.",
             "Wide side view, the whole wobbly line in frame. Everyone in the single-file line hops on one foot and "
             f"wobbles; the Baker's chef's hat flies off and orange carrots fly up out of the Farmer's basket. {LINE5}.",
             "comic boings, a hat flying, carrots thudding, a honk", retention=STUCK7),
    41: part(["pearl"], f"On the balcony at {LOC['palace']}, Pearl starts to laugh.",
             "Medium close-up. Princess Pearl's serious face twitches, she covers her mouth and giggles, and then "
             "she throws her head back and laughs and laughs, her eyes sparkling.",
             "a giggle, then a big happy laugh", retention=alone("pearl", extra=NOBODY)),
    42: say(42, ["pearl"], f"On the balcony at {LOC['palace']}, Pearl laughs out loud.",
            "Medium shot. Princess Pearl leans on the marble balcony, holding her tummy, laughing so hard that "
            "happy tears shine in her eyes, and points down at the garden. [{c1}] She laughs: {q}", PALACE, lead=0.8,
            retention=alone("pearl", extra=NOBODY)),
    43: part(["tom", "goose", "molly", "polly", "mayor", "baker", "farmer"],
             f"In {LOC['palace']}, the magic pops.",
             "Wide side view, the whole line in frame on the palace lawn. A big shimmering golden POP of sparkles "
             "bursts along the line, and everyone's hands come unstuck at once; they all wobble and fall over "
             "backwards onto the soft grass. From right to left: Tom with the golden goose, Molly, Polly, the Mayor, "
             "the Baker and the old Farmer.", "a big magical pop, comic thuds, a honk",
             retention="Exactly six people and one goose, nobody else is in the shot."),
    44: part(["molly", "polly", "mayor"], f"On the lawn at {LOC['palace']}, they laugh in a heap.",
             "Medium wide side view. On the soft green lawn, Molly, Polly and the Mayor sit in a tangled heap, his "
             "top hat squashed; they look at each other and burst out laughing. From left to right: Molly, Polly, "
             "the Mayor.", "giggles, belly laughs", retention=keep("molly", "polly", "mayor", extra=NOBODY)),
    45: say(45, ["king", "tom"], f"In {LOC['palace']}, the King thanks Tom.",
            "Medium side two-shot on the lawn. The tall King on the left shakes Tom's hand with both of his and "
            "beams; Tom on the right grins, holding the golden goose under his other arm. [{c1}] The King says: {q}",
            PALACE, lead=1.0, retention=keep("king", "tom", extra=" Tom holds one golden goose." + NOBODY)),
    46: say(46, ["pearl", "tom"], f"In {LOC['palace']}, Pearl asks Tom to be her friend.",
            "Medium side two-shot by the fountain. Princess Pearl on the left smiles warmly and holds out her hand; "
            "Tom on the right blushes and smiles. [{c1}] Pearl says: {q}", PALACE, lead=1.0,
            retention=keep("pearl", "tom", extra=NOBODY)),
    47: say(47, ["tom", "goose"], f"In {LOC['palace']}, Tom says yes.",
            "Medium-wide side view on the lawn. Tom stands on the left of the frame; the golden goose stands on the "
            "grass on the right, beside his legs, her head at the height of his belt. Tom nods happily and pats her "
            "back; she honks and flaps her shining wings, and golden feathers float in the air. One boy and one goose "
            "with one head, side by side, never overlapping. [{c1}] Tom says: {q}", PALACE, lead=1.2,
            retention=keep("tom", "goose", extra=ONE_GOOSE + NOBODY)),
    48: part(["tom", "brag", "boast"], f"In {LOC['palace']}, Tom gives golden feathers to his brothers.",
             "Medium side view on the lawn. From left to right: Tom holds out two shiny golden feathers; tall skinny "
             "Brag and short round Boast, each with a funny round bump on his head, take one each, looking "
             "embarrassed.", "a soft magical twinkle, a fountain",
             retention=keep("tom", "brag", "boast", extra=NOBODY)),
    49: say(49, ["brag", "boast"], f"In {LOC['palace']}, Brag and Boast say sorry.",
            "Medium side two-shot. Tall Brag on the left and short round Boast on the right hold their golden "
            "feathers, rub their bumps and smile sheepishly. [{c1}] Brag says: {q}", PALACE, lead=1.0,
            retention=keep("brag", "boast", extra=NOBODY)),
    50: part(["tom", "pearl", "goose"], f"Ending: {LOC['palace']} at sunset.",
             "Wide side view at sunset by the fountain. From left to right: Tom, Princess Pearl and the golden goose "
             "sit on the edge of the fountain, laughing together while golden feathers drift in the orange and pink "
             "sky.", "laughter, a fountain, a happy honk",
             retention=keep("tom", "pearl", "goose", extra=ONE_GOOSE + NOBODY)),
}

NARR_AT = {p: 0.8 for p, w, t in LINES if w == "N"}
_BED = {FOREST: "forest_bed", VILLAGE: "village_bed", PALACE: "palace_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "forest_bed": (24.0, "field recording of a calm sunny forest clearing, birdsong, a gentle breeze in pine trees, "
                         "calm continuous ambience"),
    "village_bed": (24.0, "field recording of a quiet country village on a sunny day, distant birds, a soft breeze, "
                          "calm continuous ambience"),
    "palace_bed": (24.0, "field recording of a palace garden, a gentle splashing fountain, birdsong, calm "
                         "continuous ambience"),
}
MUSIC = {
    "theme": (50, "cheerful folk children's music, fiddle, acoustic guitar and clarinet, three brothers at the edge "
                  "of a forest, storybook, instrumental, medium tempo"),
    "bonk": (48, "comic bouncy children's music, bassoon, tuba, pizzicato strings and woodblock, silly bonks, "
                 "storybook comedy, instrumental, medium tempo"),
    "magic": (56, "magical wonder children's music, celesta, harp glissandos and soft strings, a golden goose in "
                  "a tree, storybook, instrumental, medium tempo"),
    "sneaky": (64, "sneaky tiptoe children's music, pizzicato strings, bassoon and soft clarinet, a cosy inn at "
                   "night, storybook comedy, instrumental, medium tempo"),
    "stuck": (104, "silly comic march children's music, tuba, clarinet, xylophone, snare drum and slide whistle, a "
                   "wobbly parade of people stuck together, storybook comedy, instrumental, bouncy medium tempo"),
    "princess": (32, "gentle wistful children's music, solo flute and soft strings, a princess who never laughs, "
                     "storybook, instrumental, slow tempo"),
    "laugh": (56, "joyful bouncy children's music, glockenspiel, clarinet, pizzicato strings and tuba, everyone "
                  "laughing, storybook comedy, instrumental, fast tempo"),
    "happy": (60, "warm happy ending children's music, fiddle, acoustic guitar, flute and strings, friends at "
                  "sunset, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "bonk": 6, "magic": 11, "sneaky": 17, "stuck": 24, "princess": 36, "laugh": 39, "happy": 45}

POST = {
    "title": "The Golden Goose 🪿✨ | Full Funny Bedtime Story for Kids | Kindness and Sharing",
    "hook": ("Bossy Brag and Boast won't share their lunch with a tiny grey man, and BONK! 🌰 But kind little Tom "
             "shares his dry bread, and finds a goose with feathers of shining gold! ✨ Anyone who tries to pinch a "
             "golden feather gets stuck… and so does anyone who tries to pull them free! 😂 Soon a long, wobbly line "
             "is hopping behind Tom, all the way to the palace of a princess who has never laughed.\n"
             "A long 3D animated fairy tale with read-along English subtitles: silly, gentle and full of giggles."),
    "lesson": "kindness and sharing bring good luck, and laughter is the best gift of all.",
    "ages": "5–10",
    "based_on": ('Based on "The Golden Goose" by the Brothers Grimm (public domain), retold with original '
                 "characters."),
    "chapters": {1: "Three brothers", 4: "The little grey man", 11: "Tom shares", 15: "The golden goose",
                 18: "Stuck!", 32: "The wobbly parade", 36: "The princess who never laughed",
                 41: "Pearl laughs", 48: "Golden feathers for everyone"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องห่านทองคำ ข้อคิด: ความใจดีและการแบ่งปันนำโชคดีมาให้ และเสียงหัวเราะคือของขวัญที่ดีที่สุด"),
    "hashtags": ["thegoldengoose", "bedtimestory", "kidsstory", "fairytale", "grimm", "readalong"],
    "tags": ["the golden goose", "golden goose story", "brothers grimm for kids", "funny fairy tales for kids",
             "sharing story for kids", "bedtime stories for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ห่านทองคำ"],
    "thumb": "the long wobbly stuck line hopping over a hill behind Tom and the golden goose (scene 33), big text "
             "\"STUCK!\"",
    "video": "the_golden_goose_tela.mp4",
}
