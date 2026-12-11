"""Kids Tales — The Ugly Duckling, LONG version (~6:48, 50 parts). Hans Christian Andersen (public domain); original
characters. Storyboard: storyboard.md. Mild teasing only; a lonely but safe winter (no hunters, no cold danger);
growing up and finding where you belong. Kind ending: Dusty visits his old pond and the ducklings say sorry.
The 2-minute version is kept as story_2min.py.bak (+ storyboard_2min.md, audio/lines_2min).
tela lessons built in: mixed-species shots are rare (3 parts); groups get a per-part "retention" with exact counts;
no signs or labels; small characters are never "climbing onto" anything; framing instead of negation."""

SHORT = "ud"
TITLE = "The Ugly Duckling"
SUBTITLE = "a fairy tale by Hans Christian Andersen"
MORAL = "Remember: everyone grows in their own way, and in their own time."
OUT_NAME = "the_ugly_duckling"

VOICES = {
    "DUSTY": ("en-GB-ThomasNeural", "-14%", "+0Hz", "rubberband=pitch=1.28:formant=preserved"),   # shy boy
    "MAMA": ("en-US-AriaNeural", "-12%", "+0Hz", "anull"),                                        # warm mother duck
    "DUCKLING": ("en-US-AnaNeural", "-4%", "+0Hz", "rubberband=pitch=1.2:formant=shifted"),        # cheeky sibling
    "HEN": ("en-US-EmmaNeural", "-8%", "+0Hz", "anull"),                                          # bossy hen
    "CAT": ("en-US-BrianNeural", "-20%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),       # lazy drawl
    "GRACE": ("en-GB-LibbyNeural", "-14%", "+0Hz", "anull"),                                      # gentle swan
}
COLOR = {"N": "&H0000D7FF", "DUSTY": "&H00F0B070", "MAMA": "&H0060A0D0", "DUCKLING": "&H0000FFFF",
         "HEN": "&H005050FF", "CAT": "&H00309BFF", "GRACE": "&H00D0E040"}

LINES = [
    # act 1: hatching
    (1, "N", "Down by the pond, in a cosy nest among the reeds, Mama Duck sat on her eggs."),
    (2, "MAMA", "Any minute now, my little ones!"),
    (3, "N", "Crack! Crack! Out popped four fluffy yellow ducklings."),
    (4, "DUCKLING", "Hello, Mama! Hello, world!"),
    (5, "MAMA", "Oh! There's one more egg, and it's so big!"),
    (6, "N", "The big egg wobbled... and wobbled... and then, CRACK!"),
    (7, "DUSTY", "Hello? Is this my family?"),
    (8, "DUCKLING", "He's so big and grey!"),
    (9, "MAMA", "Big or small, you are all my babies."),
    # act 2: different
    (10, "N", "The next day, Mama Duck took her babies for their very first swim."),
    (11, "DUCKLING", "Look at us! Paddle, paddle, paddle!"),
    (12, "N", "Dusty splashed and flapped, and got a lily pad stuck on his head!"),
    (13, "DUCKLING", "Ha ha! Clumsy Dusty!"),
    (14, "DUSTY", "I'm trying my best..."),
    (15, "DUCKLING", "You can't play with us. You're too big!"),
    (16, "DUSTY", "Why am I not like my brothers and sisters?"),
    (17, "MAMA", "Don't listen to them, Dusty. You are special."),
    (18, "N", "But Dusty still felt different, and very alone."),
    (19, "N", "So early one morning, he set off to find where he belonged."),
    (20, "DUSTY", "Goodbye, Mama. I'll find my place."),
    # act 3: the journey
    (21, "N", "He walked through the tall reeds and over the green hills."),
    (22, "N", "At last, he came to a little cottage with a busy farmyard."),
    (23, "HEN", "And who are YOU? Can you lay eggs?"),
    (24, "DUSTY", "Um... no, I can't."),
    (25, "CAT", "Can you purr? Can you arch your back?"),
    (26, "DUSTY", "No... but I can swim!"),
    (27, "HEN", "Swim? Pfff! Then off you go!"),
    (28, "N", "So Dusty walked on, all alone, as the leaves turned red and gold."),
    (29, "N", "One evening, he saw the most beautiful birds flying across the sky."),
    (30, "DUSTY", "Oh... how I wish I could be like them!"),
    # act 4: winter
    (31, "N", "Then came a long, cold winter. The pond turned to ice."),
    (32, "DUSTY", "Brrr... I'll be brave."),
    (33, "N", "He made a snug little nest in a hollow log, and waited for spring."),
    (34, "DUSTY", "Wheee! Ice is fun!"),
    (35, "N", "Every night, he dreamed of the beautiful white birds."),
    (36, "N", "At last, the sun grew warm, and spring came back."),
    (37, "DUSTY", "My wings feel so big and strong!"),
    (38, "N", "He flapped his wings... and up, up, up he flew!"),
    # act 5: the swans
    (39, "N", "He landed on a big sparkling lake, where the beautiful white birds were swimming."),
    (40, "DUSTY", "They're so beautiful... They won't want me."),
    (41, "N", "He bowed his head down to the water... and saw his reflection."),
    (42, "DUSTY", "Is that... me?"),
    (43, "GRACE", "Hello! You're a swan, just like us. Come and join us!"),
    (44, "DUSTY", "I'm a swan! I'm really a swan!"),
    (45, "N", "Dusty swam with his new friends, happier than ever before."),
    (46, "N", "One summer day, Dusty flew back to the little pond where he was born."),
    (47, "MAMA", "Dusty? Is that you? Oh, look at you!"),
    (48, "DUCKLING", "Sorry we laughed at you, Dusty!"),
    (49, "DUSTY", "That's okay. We're still family!"),
    (50, "N", "Everyone grows in their own way, and in their own time."),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "dusty": ("Dusty, a big fluffy grey cartoon duckling with a long neck, a dark grey beak, big shy round eyes and "
              "scruffy downy feathers, standing."),
    "swan": ("a young elegant white cartoon swan with a long graceful neck, an orange beak, big kind shy eyes and "
             "wide white wings slightly open, standing."),
    "mama": ("Mama Duck, a brown cartoon mother duck with kind eyes, an orange beak and a little pink flower behind "
             "her ear, standing."),
    "ducklings": "four tiny fluffy bright-yellow cartoon ducklings standing in a row, orange beaks, cheeky smiles.",
    "hen": "a fussy plump brown cartoon farm hen with a red comb and a bossy expression, wings on hips, standing.",
    "grace": ("Grace, a graceful adult white cartoon swan with a long neck, an orange beak, gentle smiling eyes and "
              "a tiny gold crown-shaped mark on her forehead, floating."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "dusty": ("Dusty, a big scruffy fluffy grey cartoon duckling with a long neck, a dark grey beak, big shy round "
              "eyes and big dark webbed feet"),
    "swan": ("Dusty grown up, a young elegant pure-white cartoon swan with a long graceful curved neck, an orange "
             "beak, big kind shy eyes and dark webbed feet"),
    "mama": "Mama Duck, a brown cartoon mother duck with kind eyes, an orange beak and a little pink flower behind her ear",
    "ducklings": "four tiny fluffy bright-yellow cartoon ducklings with orange beaks and cheeky smiles",
    "hen": "a fussy plump brown cartoon farm hen with a big red comb and a bossy expression",
    "grace": ("Grace, a graceful adult white cartoon swan with a long curved neck, gentle smiling eyes, orange feet "
              "and a tiny gold crown on top of her head"),
}
DUCK_KEEP = ("Keep the four ducklings' faces and colours the same for the whole clip. Exactly four tiny yellow "
             "ducklings are in the scene, side by side; never a fifth one.")
FAMILY_KEEP = ("Keep Mama Duck and the four ducklings the same for the whole clip. Exactly one Mama Duck and exactly "
               "four tiny yellow ducklings are in the scene; never a copy of Mama Duck and never a fifth duckling.")
LOC = {
    "nest": "a cosy nest among tall green reeds at the edge of a sunny pond, water lilies, dragonflies",
    "pond": "a sunny little pond with reeds and lily pads",
    "hills": "green rolling hills and tall reeds under a blue sky",
    "farm": "a little old cottage farmyard with a wooden fence, a vegetable garden and a hen house",
    "autumn": "a field of golden autumn grass with red and gold leaves falling under an orange evening sky",
    "winter": "frozen reeds at the edge of a snowy, icy pond, soft falling snow",
    "lake": "a big clear lake in spring with blossoming pink trees along the shore, sparkling water, blue sky",
}

SHOT = "[Shot 1 | 0.0-8.0s] "
# a reflection is a "second copy" to the default retention ("never show a second copy"): say what the copy is
REFLECT = ("Keep <Subject 1>'s face and colours exactly the same for the whole clip. <Subject 1> is the only bird in "
           "the scene; the only other shape is his own mirror reflection in the still water right below him, which "
           "moves exactly with him. No other birds.")


def part(who, summary, shot, sound, cues=None, lead=1.4, **kw):
    p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    return p


PARTS = {
    # ---------------- act 1: hatching ----------------
    1: part(["mama"], f"In {LOC['nest']}, Mama Duck sits on her eggs.",
            "Wide establishing shot, slow push-in over the sunny pond to the cosy nest in the reeds, where Mama Duck, "
            "with the little pink flower behind her ear, sits proudly on her eggs.",
            "pond ambience, birds, dragonflies buzzing, soft water lapping"),
    2: part(["mama"], f"In {LOC['nest']}, the eggs begin to wobble.",
            "Medium shot. Mama Duck looks down happily as the eggs under her wobble and rock. [{c1}] She says: "
            + q(2), "pond ambience", cues=["p02_1_mama.wav"], lead=1.8),
    3: part(["mama", "ducklings"], f"In {LOC['nest']}, four yellow ducklings hatch.",
            "Medium shot. Four eggs crack open one after another in the nest and four fluffy yellow ducklings pop "
            "out and shake off their shells, while Mama Duck watches with shining eyes.",
            "egg shells cracking, tiny cheeps, soft happy quack", retention=FAMILY_KEEP),
    4: part(["ducklings"], f"In {LOC['nest']}, the ducklings say hello.",
            "Medium close-up. The four fluffy yellow ducklings stand side by side in a row in the nest, flap their "
            "tiny wings and cheep. [{c1}] One of them says: " + q(4),
            "pond ambience", cues=["p04_1_duckling.wav"], lead=1.6, retention=DUCK_KEEP),
    5: part(["mama"], f"In {LOC['nest']}, one big egg is still there.",
            "Medium close-up. Mama Duck turns and her eyes go wide at one very big speckled egg still lying in the "
            "nest. [{c1}] She says: " + q(5), "pond ambience", cues=["p05_1_mama.wav"], lead=1.8),
    6: part([], f"In {LOC['nest']}, the big egg cracks.",
            "Close-up of one very big speckled egg in the nest among the reeds. It wobbles, rocks, wobbles again, "
            "and a long zig-zag crack runs across the shell.",
            "a wobbling egg, a long creaky crack, a curious hush"),
    7: part(["dusty"], f"In {LOC['nest']}, a big grey duckling hatches.",
            "Medium close-up. Dusty, a big scruffy grey duckling, sits in the broken shell of the big egg, a piece of "
            "shell on his head, and blinks his big shy eyes. [{c1}] He asks: " + q(7),
            "pond ambience", cues=["p07_1_dusty.wav"], lead=2.2),
    8: part(["ducklings"], f"In {LOC['nest']}, the ducklings stare at the new duckling.",
            "Medium shot. The four fluffy yellow ducklings stand side by side in a row, staring up with wide eyes "
            "at someone big out of the frame. [{c1}] One of them says: " + q(8) + " and they giggle.",
            "pond ambience", cues=["p08_1_duckling.wav"], lead=1.6, retention=DUCK_KEEP),
    9: part(["mama"], f"In {LOC['nest']}, Mama Duck loves all her babies.",
            "Medium close-up. Mama Duck smiles warmly and spreads her wings wide like a big hug. [{c1}] She says: "
            + q(9), "pond ambience", cues=["p09_1_mama.wav"], lead=1.4),
    # ---------------- act 2: different ----------------
    10: part(["mama", "ducklings"], f"On {LOC['pond']}, Mama Duck leads the first swim.",
             "Wide shot. Mama Duck glides across the sunny pond and the four yellow ducklings paddle behind her in a "
             "neat line, little ripples spreading.",
             "gentle water ripples, happy cheeps, birds", retention=FAMILY_KEEP),
    11: part(["ducklings"], f"On {LOC['pond']}, the ducklings swim perfectly.",
             "Medium shot on the water. The four yellow ducklings paddle side by side in a perfect row, proudly "
             "lifting their beaks. [{c1}] One of them sings: " + q(11),
             "pond ambience", cues=["p11_1_duckling.wav"], lead=1.4, retention=DUCK_KEEP),
    12: part(["dusty"], f"On {LOC['pond']}, Dusty is clumsy in the water.",
             "Medium shot on the water. Dusty splashes and flaps his big feet, dips under the water and pops back up "
             "with a round green lily pad stuck on his head.",
             "big clumsy splashes, a funny bloop, water dripping"),
    13: part(["ducklings"], f"On {LOC['pond']}, the ducklings laugh.",
             "Medium close-up on the water. The four yellow ducklings bob side by side, pointing their wings and "
             "laughing. [{c1}] One of them giggles: " + q(13),
             "pond ambience", cues=["p13_1_duckling.wav"], lead=1.4, retention=DUCK_KEEP),
    14: part(["dusty"], f"On {LOC['pond']}, Dusty feels sad.",
             "Close-up. Dusty, with water dripping from his scruffy grey feathers, lowers his head and lets the lily "
             "pad slide off. [{c1}] He says quietly: " + q(14), "pond ambience", cues=["p14_1_dusty.wav"], lead=1.8),
    15: part(["ducklings"], f"By {LOC['pond']}, the ducklings will not let Dusty play.",
             "Medium shot on the grassy bank. The four yellow ducklings play leapfrog side by side, then stop and "
             "wave their wings at someone out of the frame. [{c1}] One of them says: " + q(15),
             "pond ambience", cues=["p15_1_duckling.wav"], lead=2.0, retention=DUCK_KEEP),
    16: part(["dusty"], f"Alone at the edge of {LOC['pond']}, Dusty looks at his reflection.",
             "Medium close-up. Dusty sits alone at the edge of the pond and looks down at his grey reflection in "
             "the still water. [{c1}] He sighs: " + q(16), "pond ambience", cues=["p16_1_dusty.wav"], lead=1.4, retention=REFLECT),
    17: part(["mama", "dusty"], f"By {LOC['pond']}, Mama Duck comforts Dusty.",
             "Medium shot, golden evening light. Mama Duck sits on the grass by the pond and wraps one brown wing "
             "around Dusty, the scruffy grey duckling, who leans against her side. She looks down at him with a "
             "loving smile. [{c1}] She says softly: " + q(17),
             "pond ambience", cues=["p17_1_mama.wav"], lead=1.4),
    18: part(["dusty"], f"At night by {LOC['pond']}, Dusty cannot sleep.",
             "Medium shot, moonlit night. Dusty sits awake on his own at the edge of the reeds, looking up at the "
             "big round moon, while the pond sparkles quietly.",
             "crickets, frogs croaking softly, a quiet night breeze"),
    19: part(["dusty"], f"At dawn, Dusty sets off from {LOC['pond']}.",
             "Wide shot at dawn, pink sky. Dusty waddles away from the pond along a narrow path through the tall "
             "reeds, a tiny bundle of leaves on his back.",
             "morning birds, rustling reeds, soft footsteps"),
    20: part(["dusty"], f"At dawn by {LOC['pond']}, Dusty says goodbye.",
             "Medium close-up at dawn. Dusty stops, looks back over his shoulder towards the pond with a little tear "
             "in his eye. [{c1}] He whispers: " + q(20), "pond ambience", cues=["p20_1_dusty.wav"], lead=1.6),
    # ---------------- act 3: the journey ----------------
    21: part(["dusty"], f"Dusty walks across {LOC['hills']}.",
             "Wide shot. Little Dusty waddles alone over the green rolling hills and through the tall reeds, a tiny "
             "figure under the big blue sky.",
             "breeze over the hills, birds, distant cowbells"),
    22: part([], f"A view of {LOC['farm']}.",
             "Wide establishing shot of a little old cottage with a thatched roof, a wooden fence, a vegetable "
             "garden and a small hen house, chickens pecking in the yard.",
             "farmyard ambience, clucking hens, a distant rooster"),
    23: part(["hen"], f"In {LOC['farm']}, a bossy hen questions Dusty.",
             "Medium close-up. The bossy hen puts her wings on her hips and looks down her beak at someone out of "
             "the frame. [{c1}] She clucks: " + q(23), "farm ambience", cues=["p23_1_hen.wav"], lead=1.4),
    24: part(["dusty"], f"In {LOC['farm']}, Dusty answers shyly.",
             "Medium close-up. Dusty shuffles his big feet in the dust and looks down shyly. [{c1}] He says: "
             + q(24), "farm ambience", cues=["p24_1_dusty.wav"], lead=1.6),
    25: part([], f"In {LOC['farm']}, a lazy ginger cat joins in.",
             "Medium close-up. A plump ginger cat lies on top of the wooden fence post, half-closes its eyes and "
             "stretches lazily. [{c1}] It drawls: " + q(25), "farm ambience", cues=["p25_1_cat.wav"], lead=1.4),
    26: part(["dusty"], f"In {LOC['farm']}, Dusty says what he can do.",
             "Medium close-up. Dusty lifts his head a little and gives a small hopeful smile. [{c1}] He says: "
             + q(26), "farm ambience", cues=["p26_1_dusty.wav"], lead=1.4),
    27: part(["hen"], f"In {LOC['farm']}, the hen sends Dusty away.",
             "Medium shot. The bossy hen rolls her eyes, flaps one wing and points it out of the frame. [{c1}] She "
             "says: " + q(27), "farm ambience", cues=["p27_1_hen.wav"], lead=1.4),
    28: part(["dusty"], f"Dusty walks on through {LOC['autumn']}.",
             "Wide shot. Dusty waddles alone along a path through the golden grass while red and gold leaves swirl "
             "down around him.",
             "autumn wind, rustling leaves, a lonely bird call"),
    29: part([], f"Over {LOC['autumn']}, swans fly south.",
             "Wide shot of the orange evening sky. A flock of beautiful white swans flies across the sky in a long "
             "graceful line, their wide wings glowing in the sunset.",
             "soft whooshing wings, gentle wind, distant calls"),
    30: part(["dusty"], f"In {LOC['autumn']}, Dusty watches the swans fly away.",
             "Medium close-up, orange sunset light. Dusty looks up at the sky with big shining eyes, his beak open "
             "in wonder. [{c1}] He says: " + q(30), "autumn ambience", cues=["p30_1_dusty.wav"], lead=1.6),
    # ---------------- act 4: winter ----------------
    31: part([], f"Winter comes: {LOC['winter']}.",
             "Wide shot. Snow falls softly over the pond, and the water slowly freezes into shiny white ice among "
             "the frozen reeds.",
             "soft winter wind, ice creaking gently"),
    32: part(["dusty"], f"In {LOC['winter']}, Dusty is cold but brave.",
             "Medium close-up. Dusty, with snowflakes on his scruffy grey feathers, puffs himself up into a fluffy "
             "ball to keep warm. [{c1}] He shivers and says: " + q(32),
             "winter ambience", cues=["p32_1_dusty.wav"], lead=1.6),
    33: part(["dusty"], f"In {LOC['winter']}, Dusty makes a snug nest.",
             "Medium shot. Dusty pushes dry grass and leaves into a hollow log among the snowy reeds, then curls up "
             "inside it, snug and safe.",
             "rustling dry grass, soft wind outside, a contented sigh"),
    34: part(["dusty"], f"On {LOC['winter']}, Dusty slides on the ice.",
             "Medium shot. Dusty slides across the frozen pond on his big feet, wings out, and spins around happily. "
             "[{c1}] He laughs: " + q(34), "winter ambience", cues=["p34_1_dusty.wav"], lead=1.6),
    35: part(["dusty"], f"At night in {LOC['winter']}, Dusty dreams.",
             "Medium shot, starry night. Dusty sleeps curled up in the hollow log, smiling; above him, soft dreamy "
             "shapes of white swans glide across the stars.",
             "a quiet winter night, a soft magical shimmer"),
    36: part([], "Spring comes back to the pond.",
             "Wide shot, time-lapse. The snow melts away, the ice on the pond cracks and sparkles, green buds pop "
             "out on the reeds and pink blossoms open on the trees.",
             "dripping melting snow, birds returning, a gentle spring breeze"),
    37: part(["swan"], "In spring, Dusty has grown up.",
             "Medium shot. Dusty, now a young white swan, steps out of the hollow log into the spring sunshine and "
             "stretches his wide white wings. [{c1}] He says: " + q(37),
             "lake ambience", cues=["p37_1_dusty.wav"], lead=2.2),
    38: part(["swan"], "Dusty flies for the first time.",
             "Wide shot. Dusty, the young white swan, runs across the water flapping his wide wings and lifts up "
             "into the blue sky, flying over the green spring hills.",
             "big wing flaps, rushing wind, joyful birdsong"),
    # ---------------- act 5: the swans ----------------
    39: part([], f"A quiet nature view of {LOC['lake']}, with five white swans on the water.",
             "High wide aerial landscape shot, slowly gliding over the big sparkling lake with pink blossom trees "
             "along the far shore; down on the open water, five beautiful white swans glide gracefully in a line, "
             "leaving soft ripples.",
             "lake ambience, gentle ripples, birdsong",
             retention=("A quiet nature landscape. The only living things in the scene are the five white swans far "
                        "away on the water; keep the lake, trees and light the same for the whole clip.")),
    40: part(["swan"], f"By {LOC['lake']}, Dusty hides shyly in the reeds.",
             "Medium close-up. Dusty, the young white swan, peeks shyly out from behind the tall reeds at the edge "
             "of the lake. [{c1}] He whispers: " + q(40), "lake ambience", cues=["p40_1_dusty.wav"], lead=1.6),
    41: part(["swan"], f"On {LOC['lake']}, Dusty bows his head to the water.",
             "Medium shot. Dusty, the young white swan, floats alone near the reeds and slowly bows his long neck "
             "down towards the still water.",
             "soft water ripples, a hush", retention=REFLECT),
    42: part(["swan"], f"On {LOC['lake']}, Dusty sees his reflection.",
             "Bright sunny morning. Close-up side view: Dusty, the young white swan, bends his long neck down over the "
             "calm clear water, his orange beak almost touching it, and stares at his own mirror reflection just "
             "below him, an upside-down copy of his white face. He blinks in wonder. [{c1}] He whispers: " + q(42),
             "lake ambience", cues=["p42_1_dusty.wav"], lead=2.4, retention=REFLECT),
    43: part(["grace"], f"On {LOC['lake']}, Grace the swan welcomes Dusty.",
             "Medium close-up. Grace, the graceful white swan with the tiny gold crown on her head, glides up with a warm "
             "smile and bows her long neck kindly. [{c1}] She says: " + q(43),
             "lake ambience", cues=["p43_1_grace.wav"], lead=1.2),
    44: part(["swan"], f"On {LOC['lake']}, Dusty is overjoyed.",
             "Medium shot. Dusty, the young white swan, lifts his head high, spreads his wide wings and spins "
             "round on the sparkling water. [{c1}] He cries happily: " + q(44),
             "lake ambience", cues=["p44_1_dusty.wav"], lead=1.4),
    45: part(["swan", "grace"], f"On {LOC['lake']}, Dusty swims with Grace.",
             "Wide side view. Two white swans glide side by side across the sparkling lake: Dusty with his big shy "
             "eyes and Grace with her tiny gold crown, under the pink blossom trees.",
             "lake ambience, gentle ripples, soft happy music of birds",
             retention=("Keep both swans the same for the whole clip. Exactly two swans are in the scene, side by "
                        "side: Dusty and Grace with the tiny gold crown; never a copy of either.")),
    46: part(["swan"], "Dusty flies back to the pond where he was born.",
             "Wide shot, summer. Dusty, the young white swan, flies low over the green hills and glides down to land "
             "softly on the little pond with the reeds and lily pads.",
             "wings swooshing, a soft splash, pond ambience"),
    47: part(["mama"], f"On {LOC['pond']}, Mama Duck sees Dusty again.",
             "Medium close-up. Mama Duck, with the little pink flower behind her ear, looks up in surprise, then her "
             "face fills with joy. [{c1}] She says: " + q(47), "pond ambience", cues=["p47_1_mama.wav"], lead=1.4),
    48: part(["ducklings"], f"On {LOC['pond']}, the ducklings say sorry.",
             "Medium close-up on the water. The four yellow ducklings bob side by side and look down shyly, then up "
             "with sorry eyes. [{c1}] One of them says: " + q(48),
             "pond ambience", cues=["p48_1_duckling.wav"], lead=1.6, retention=DUCK_KEEP),
    49: part(["swan"], f"On {LOC['pond']}, Dusty forgives them.",
             "Medium close-up. Dusty, the young white swan, smiles kindly and bows his long neck down. [{c1}] He "
             "says: " + q(49), "pond ambience", cues=["p49_1_dusty.wav"], lead=1.4),
    50: part(["swan", "mama", "ducklings"], f"At sunset on {LOC['pond']}, the whole family swims together.",
             "Wide shot at golden sunset. Dusty, the young white swan, glides across the pond in front, Mama Duck "
             "swims behind him and the four yellow ducklings paddle in a neat line behind her.",
             "gentle ripples, happy cheeps, evening birds",
             retention=("Keep everyone the same for the whole clip. Exactly one white swan, one Mama Duck and four "
                        "yellow ducklings are in the scene; never a copy of anyone and never a fifth duckling.")),
}

NARR_AT = {1: 0.8, 3: 0.8, 6: 1.0, 10: 0.8, 12: 0.8, 18: 0.8, 19: 0.8, 21: 0.8, 22: 0.8, 28: 0.8, 29: 0.8,
           31: 0.8, 33: 0.8, 35: 0.8, 36: 0.8, 38: 0.8, 39: 0.6, 41: 0.8, 45: 0.8, 46: 0.8, 50: 0.8}
_BED = {"pond ambience": "pond_bed", "farm ambience": "farm_bed", "autumn ambience": "autumn_bed",
        "winter ambience": "winter_bed", "lake ambience": "lake_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "pond_bed": (24.0, "sunny pond by the reeds, birds singing, frogs, gentle water lapping, calm continuous ambience"),
    "farm_bed": (24.0, "field recording of a sunny countryside farmyard, hens clucking, songbirds, a gentle breeze, "
                       "calm continuous ambience"),
    "autumn_bed": (24.0, "field recording of an open meadow in autumn, wind blowing through dry grass, rustling "
                         "leaves, a few distant birds, calm continuous ambience"),
    "winter_bed": (24.0, "field recording of a snowy countryside in winter, steady soft cold wind, faint crow calls "
                         "far away, calm continuous ambience"),
    "lake_bed": (24.0, "field recording of a big lake shore in spring, songbirds singing, water gently lapping on "
                       "the shore, calm continuous ambience"),
}
MUSIC = {
    "theme": (85, "gentle playful children's music, pizzicato strings, flute, clarinet and glockenspiel, curious and "
                  "warm, storybook, instrumental, medium tempo"),
    "lonely": (95, "tender gentle children's music, solo piano and soft strings, a little sad but warm and hopeful, "
                   "storybook, instrumental, slow tempo"),
    "journey": (90, "wandering storybook children's music, acoustic guitar, oboe and soft strings, autumn longing and "
                    "a little cheeky, instrumental, medium tempo"),
    "winter": (75, "quiet wintery children's music, celesta, music box and soft strings, brave and peaceful, "
                   "storybook, instrumental, slow tempo"),
    "swan": (110, "soaring uplifting children's music, harp, strings, flute and glockenspiel, joyful and moving, "
                  "storybook happy ending, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "lonely": 10, "journey": 21, "winter": 31, "swan": 39}

POST = {
    "title": "The Ugly Duckling 🦢 | Full Bedtime Story for Kids | Everyone Grows in Their Own Time",
    "hook": ("When the last big egg cracks, out tumbles Dusty: big, grey and scruffy, and not like his fluffy "
             "yellow brothers and sisters at all. 🐣 The ducklings laugh, the bossy farm hen sends him away, and "
             "Dusty spends a long, brave winter all alone. ❄️ But when spring comes, he looks into the lake... "
             "and sees something wonderful. 🦢✨\n"
             "A long, gentle 3D animated fairy tale with read-along English subtitles and a kind ending: Dusty "
             "flies home, and his family says sorry."),
    "lesson": "everyone grows in their own way, and in their own time. Be kind to someone who is different.",
    "ages": "3–8",
    "based_on": ('Based on Hans Christian Andersen\'s fairy tale "The Ugly Duckling" (public domain), retold with '
                 "original characters and only mild teasing."),
    "chapters": {1: "One more egg!", 10: "Dusty feels different", 21: "Where do I belong?",
                 31: "A long, cold winter", 39: "The beautiful swans", 46: "Home again"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องลูกเป็ดขี้เหร่ ข้อคิด: ทุกคนเติบโตในแบบของตัวเอง และใจดีกับคนที่แตกต่าง"),
    "hashtags": ["theuglyduckling", "bedtimestory", "kidsstory", "fairytale", "storiesforkids", "readalong"],
    "tags": ["the ugly duckling", "ugly duckling story", "hans christian andersen", "swan story for kids",
             "bedtime stories for kids", "fairy tales for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "ลูกเป็ดขี้เหร่"],
    "thumb": "Dusty the swan looking at his reflection in the lake (scene 42), big text \"IS THAT ME?\"",
    "video": "the_ugly_duckling_tela.mp4",
}
