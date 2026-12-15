"""Kids Tales — The Three Billy Goats Gruff, LONG version (~6:48, 50 parts). Norwegian folk tale (Asbjørnsen and
Moe, public domain), original characters. Kind ending for ages 3–8: Big Billy butts the troll into the river, then the
goats pull him out; the troll admits he is grumpy because he is hungry and lonely, shares the meadow's apples with
them, and becomes the friendly keeper of the bridge. The three goats never look alike: tiny white, medium brown with
a green scarf, huge dark grey with curly horns. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "bgg"
TITLE = "The Three Billy Goats Gruff"
SUBTITLE = "a Norwegian folk tale"
MORAL = "Remember: be clever and brave, and a little kindness can turn a grump into a friend!"
OUT_NAME = "the_three_billy_goats_gruff"
NOTE = ("Norwegian folk tale, original characters. The troll lands in the river, the goats pull him out, and he "
        "becomes their friend and the keeper of the bridge.")
RISK = ["Three goats in one shot (2, 4, 38, 44, 49): side by side, left to right, tiny white / medium brown with "
        "green scarf / huge grey with curly horns; exact count.",
        "Goat on the bridge + troll (13–17, 20–24, 27–30): side view, goat on the left on the planks, troll's head "
        "and arms over the edge on the right.",
        "Troll flies into the river (32–33): action shot, may need a re-roll."]

VOICES = {
    "LITTLE": ("en-US-AnaNeural", "-4%", "+0Hz", "rubberband=pitch=1.15:formant=shifted"),         # tiny kid goat
    "MIDDLE": ("en-US-ChristopherNeural", "-6%", "+0Hz", "rubberband=pitch=1.12:formant=preserved"),  # middle goat
    "BIG": ("en-GB-RyanNeural", "-14%", "+0Hz", "rubberband=pitch=0.85:formant=preserved"),         # big goat
    "TROLL": ("en-US-GuyNeural", "-10%", "+0Hz", "rubberband=pitch=0.8:formant=shifted"),           # grumpy troll
}
COLOR = {"N": "&H0000D7FF", "LITTLE": "&H00F0F0F0", "MIDDLE": "&H0050C050", "BIG": "&H00C0C0C0",
         "TROLL": "&H0050E0A0"}

LINES = [
    # act 1: the hungry goats
    (1, "N", "Once upon a time, beside a rushing river, there was a rickety old wooden bridge."),
    (2, "N", "On one side of the river lived three billy goats, and their name was Gruff."),
    (3, "N", "There was Little Billy, Middle Billy, and Big Billy Gruff."),
    (4, "N", "Their hillside was dry and brown, and their tummies were rumbling."),
    (5, "LITTLE", "I'm so hungry! There's nothing left to eat!"),
    (6, "N", "But across the river was a meadow full of sweet green grass and juicy apples."),
    (7, "MIDDLE", "If only we could cross the bridge!"),
    (8, "BIG", "But under that bridge lives a very grumpy troll."),
    (9, "N", "The troll was big and lumpy, with a nose like a potato, and he did not like visitors."),
    (10, "TROLL", "My bridge! Mine! Nobody crosses my bridge!"),
    # act 2: Little Billy crosses
    (11, "N", "But Little Billy was so hungry that he decided to try."),
    (12, "N", "Trip, trap, trip, trap, went his little hooves on the wooden bridge."),
    (13, "TROLL", "Who's that trip-trapping over my bridge?"),
    (14, "LITTLE", "It's only me, Little Billy Gruff. I'm going to the meadow."),
    (15, "TROLL", "Oh no you're not! I'm going to gobble you up!"),
    (16, "LITTLE", "Please don't! I'm too small. Wait for my bigger brother!"),
    (17, "TROLL", "Bigger, eh? Hmm... Off you go, then!"),
    (18, "N", "So Little Billy skipped across to the meadow and munched the sweet green grass."),
    # act 3: Middle Billy crosses
    (19, "N", "Next came Middle Billy Gruff. Trip, trap, trip, trap!"),
    (20, "TROLL", "Who's that trip-trapping over my bridge?"),
    (21, "MIDDLE", "It's me, Middle Billy Gruff. I'm going to the meadow too."),
    (22, "TROLL", "Oh no you're not! I'm going to gobble you up!"),
    (23, "MIDDLE", "Oh, don't eat me! Wait for my big brother. He's much, much bigger!"),
    (24, "TROLL", "Much, much bigger? Hmm... Go on, then!"),
    (25, "N", "So Middle Billy trotted across and joined his little brother in the meadow."),
    # act 4: Big Billy and the splash
    (26, "N", "Then came Big Billy Gruff. TRIP, TRAP! The whole bridge shook!"),
    (27, "TROLL", "Who's that trip-trapping over my bridge?"),
    (28, "BIG", "It's me! Big Billy Gruff!"),
    (29, "TROLL", "Then I'm going to gobble you up!"),
    (30, "BIG", "Well, come up here and try!"),
    (31, "N", "The troll climbed onto the bridge, and Big Billy lowered his great curly horns."),
    (32, "N", "He charged! Thud! The troll flew up into the air..."),
    (33, "N", "...and landed in the river with an enormous splash!"),
    (34, "N", "The rushing water carried him away, bobbing like a cork."),
    (35, "TROLL", "Help! Help! I can't swim very well!"),
    # act 5: kindness
    (36, "N", "Big Billy heard him, and he did not walk away."),
    (37, "BIG", "Little brothers, quick! Help me pull him out!"),
    (38, "N", "The three goats held out a long branch, and the troll grabbed on tight."),
    (39, "N", "Heave! Ho! They pulled the dripping troll onto the riverbank."),
    (40, "TROLL", "You saved me! Even after I was so grumpy?"),
    (41, "LITTLE", "Why are you so grumpy, Mr. Troll?"),
    (42, "TROLL", "Because I'm always hungry, and nobody ever visits me."),
    (43, "MIDDLE", "Then come and eat with us! There's plenty for everyone."),
    (44, "N", "So the troll shared the meadow's apples and berries with the three billy goats."),
    (45, "TROLL", "Mmm! This is much nicer than gobbling goats!"),
    (46, "N", "From then on, the troll looked after the bridge, and helped everyone across."),
    (47, "TROLL", "Good morning, Little Billy! Mind the wobbly plank!"),
    (48, "LITTLE", "Thank you, Mr. Troll!"),
    (49, "N", "And the three billy goats Gruff grew big and happy on the sweet green grass."),
    (50, "N", "Friends forever! Snip, snap, snout, this tale's told out!"),
]

BOARDS = {
    "little": ("Little Billy Gruff, a tiny fluffy white cartoon baby goat with stubby little horn buds, a little red "
               "bell on a collar and big shiny eyes, standing on four legs, no clothes."),
    "middle": ("Middle Billy Gruff, a medium-sized light-brown cartoon goat with short pointy horns, a small tuft of "
               "beard and a green knitted scarf, standing on four legs, no other clothes."),
    "big": ("Big Billy Gruff, a huge strong dark-grey cartoon billy goat with enormous curly horns, a long white beard "
            "and kind eyes, standing on four legs, no clothes."),
    "troll": ("a big lumpy green cartoon troll with a huge potato nose, messy orange hair, small eyes under bushy "
              "eyebrows, a patched brown tunic and big bare feet, grumpy but silly-looking, standing."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "little": "Little Billy Gruff, a tiny fluffy white cartoon baby goat with a little red bell, no clothes",
    "middle": ("Middle Billy Gruff, a medium-sized light-brown cartoon goat with short pointy horns and a green "
               "knitted scarf"),
    "big": "Big Billy Gruff, a huge dark-grey cartoon billy goat with enormous curly horns and a long white beard",
    "troll": ("the troll, a big lumpy green cartoon troll with a huge potato nose, messy orange hair and a patched "
              "brown tunic"),
}
SHORTD = {"little": "Little Billy, the tiny white goat with the red bell",
          "middle": "Middle Billy, the brown goat with the green scarf",
          "big": "Big Billy, the huge grey goat with curly horns",
          "troll": "the green troll with the potato nose"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

SIZES = " Little Billy is tiny, Middle Billy is medium, Big Billy is huge."
ROW = "From left to right: tiny white Little Billy, medium brown Middle Billy in his green scarf, and huge grey Big Billy"
LOC = {
    "river": "a rushing blue river in a green valley, crossed by a rickety old wooden bridge with a rope railing",
    "hill": "a dry brown hillside with bare bushes on the near side of the river",
    "bridge": "the rickety old wooden bridge over the rushing river, seen from the side",
    "under": "the dark damp space under the wooden bridge, mossy stones by the rushing water",
    "meadow": "a lush green meadow with flowers and red apple trees on the far side of the river",
    "bank": "the grassy riverbank just below the bridge",
}
RIVER, MEADOW, UNDER = "river ambience", "meadow ambience", "under-bridge ambience"

PARTS = {
    # ---------------- act 1: the hungry goats ----------------
    1: part([], f"Opening: {LOC['river']}.",
            "Wide establishing shot, slow push-in along the green valley towards a rickety old wooden bridge over a "
            "rushing blue river; on the far side, a lush green meadow with red apple trees.",
            "a rushing river, birds, wind", retention=EMPTY + NOBODY),
    2: part(["little", "middle", "big"], f"On {LOC['hill']}, the three billy goats.",
            f"Medium wide side view. {ROW}, stand side by side in a row on the dry brown hillside, looking at the "
            "camera.", "bleats, wind", retention=keep("little", "middle", "big", extra=SIZES + NOBODY)),
    3: part(["little", "middle", "big"], f"On {LOC['hill']}, the goats introduce themselves.",
            f"Medium side view. {ROW}, each nod one after another from left to right, Little Billy's red bell "
            "jingling.", "a tiny bell, three bleats", retention=keep("little", "middle", "big", extra=SIZES + NOBODY)),
    4: part(["little", "middle", "big"], f"On {LOC['hill']}, nothing left to eat.",
            f"Medium wide side view. {ROW}, sniff at the dry brown ground and the bare bushes, their tummies "
            "rumbling loudly.", "rumbling tummies, a dry wind",
            retention=keep("little", "middle", "big", extra=SIZES + NOBODY)),
    5: say(5, ["little"], f"On {LOC['hill']}, Little Billy is hungry.",
           "Medium close-up. Little Billy, the tiny white goat, flops down on the dry grass and looks up with big "
           "sad eyes. [{c1}] He bleats: {q}", RIVER, lead=1.0, retention=alone("little", extra=NOBODY)),
    6: part([], f"Across the river, {LOC['meadow']}.",
            "Wide shot across the rushing river: the lush green meadow on the far side, full of flowers and red "
            "apple trees, glowing in the sunshine.", "birdsong, a gentle breeze", retention=EMPTY + NOBODY),
    7: say(7, ["middle"], f"On {LOC['hill']}, Middle Billy looks at the bridge.",
           "Medium shot. Middle Billy, the brown goat in the green scarf, gazes longingly towards the bridge and "
           "licks his lips. [{c1}] He sighs: {q}", RIVER, lead=1.0, retention=alone("middle", extra=NOBODY)),
    8: say(8, ["big"], f"On {LOC['hill']}, Big Billy warns about the troll.",
           "Medium close-up. Big Billy, the huge grey goat, narrows his eyes and lowers his voice, his long white "
           "beard swaying. [{c1}] He says: {q}", RIVER, lead=1.0, retention=alone("big", extra=NOBODY)),
    9: part(["troll"], f"In {LOC['under']}, the grumpy troll.",
            "Medium shot under the bridge. The big lumpy green troll sits on a mossy stone by the water, scratching "
            "his potato nose and frowning, drips falling from the planks above.", "dripping water, a grumpy snort",
            retention=alone("troll", extra=NOBODY)),
    10: say(10, ["troll"], f"In {LOC['under']}, the troll grumbles.",
            "Medium close-up. The troll shakes his big green fist at the planks above his head, his messy orange "
            "hair bouncing. [{c1}] He grumbles: {q}", UNDER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    # ---------------- act 2: Little Billy crosses ----------------
    11: part(["little"], f"At {LOC['bridge']}, Little Billy decides to try.",
             "Medium shot at the near end of the bridge. Little Billy takes a deep breath, puffs out his tiny chest "
             "and steps up onto the first wooden plank.", "a gulp, the rushing river",
             retention=alone("little", extra=NOBODY)),
    12: part(["little"], f"On {LOC['bridge']}, trip, trap.",
             "Medium side view. Little Billy trots from left to right across the rickety wooden bridge, his tiny "
             "hooves tapping the planks, his red bell jingling.", "trip, trap, trip, trap, a tiny bell",
             retention=alone("little", extra=NOBODY)),
    13: say(13, ["little", "troll"], f"On {LOC['bridge']}, the troll pops up.",
            "Medium side two-shot. Tiny Little Billy freezes in the middle of the bridge on the left; on the right, "
            "the troll's big green head and hands pop up over the edge of the planks, glaring. [{c1}] The troll "
            "roars: {q}", UNDER, lead=0.8,
            retention=keep("little", "troll", extra=" The troll's head and hands are over the edge of the bridge." +
                           NOBODY)),
    14: say(14, ["little", "troll"], f"On {LOC['bridge']}, Little Billy answers.",
            "Medium side two-shot. Little Billy on the left trembles and gives a small polite smile; the troll on "
            "the right leans on the planks, sniffing. [{c1}] Little Billy says in a tiny voice: {q}", RIVER, lead=1.0,
            retention=keep("little", "troll", extra=NOBODY)),
    15: say(15, ["troll"], f"On {LOC['bridge']}, the troll threatens.",
            "Medium close-up. The troll licks his lips and rubs his tummy, his little eyes wide and greedy. [{c1}] He "
            "roars: {q}", UNDER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    16: say(16, ["little", "troll"], f"On {LOC['bridge']}, Little Billy's clever idea.",
            "Medium side two-shot. Little Billy on the left holds up one tiny hoof and shakes his head; the troll on "
            "the right scratches his chin, thinking. [{c1}] Little Billy says quickly: {q}", RIVER, lead=0.8,
            retention=keep("little", "troll", extra=NOBODY)),
    17: say(17, ["troll"], f"On {LOC['bridge']}, the troll lets him go.",
            "Medium close-up. The troll squints, thinks hard, then waves one big green hand lazily. [{c1}] He "
            "grunts: {q}", UNDER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    18: part(["little"], f"In {LOC['meadow']}, Little Billy eats.",
             "Medium shot. Little Billy skips happily through the lush green meadow and munches a big mouthful of "
             "sweet grass among the flowers.", "happy munching, birdsong", retention=alone("little", extra=NOBODY)),
    # ---------------- act 3: Middle Billy crosses ----------------
    19: part(["middle"], f"On {LOC['bridge']}, Middle Billy crosses.",
             "Medium side view. Middle Billy, the brown goat in the green scarf, trots from left to right across the "
             "rickety bridge, the planks creaking.", "trip, trap, trip, trap, creaking wood",
             retention=alone("middle", extra=NOBODY)),
    20: say(20, ["middle", "troll"], f"On {LOC['bridge']}, the troll pops up again.",
            "Medium side two-shot. Middle Billy stops on the bridge on the left; on the right, the troll's big green "
            "head and hands pop up over the edge of the planks. [{c1}] The troll roars: {q}", UNDER, lead=0.8,
            retention=keep("middle", "troll", extra=" The troll's head and hands are over the edge of the bridge." +
                           NOBODY)),
    21: say(21, ["middle", "troll"], f"On {LOC['bridge']}, Middle Billy answers.",
            "Medium side two-shot. Middle Billy on the left straightens his green scarf and answers bravely; the "
            "troll on the right leans closer. [{c1}] Middle Billy says: {q}", RIVER, lead=1.0,
            retention=keep("middle", "troll", extra=NOBODY)),
    22: say(22, ["troll"], f"On {LOC['bridge']}, the troll threatens again.",
            "Medium close-up. The troll bares his crooked teeth in a silly grin and rubs his hands together. [{c1}] "
            "He roars: {q}", UNDER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    23: say(23, ["middle", "troll"], f"On {LOC['bridge']}, Middle Billy's clever idea.",
            "Medium side two-shot. Middle Billy on the left points back over his shoulder towards the hillside; the "
            "troll on the right's eyes grow wide. [{c1}] Middle Billy says: {q}", RIVER, lead=0.8,
            retention=keep("middle", "troll", extra=NOBODY)),
    24: say(24, ["troll"], f"On {LOC['bridge']}, the troll lets him pass.",
            "Medium close-up. The troll licks his lips greedily, imagining an even bigger meal, and waves him on. "
            "[{c1}] He grunts: {q}", UNDER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    25: part(["little", "middle"], f"In {LOC['meadow']}, two brothers eat.",
             "Medium side two-shot. Little Billy on the left and Middle Billy on the right munch sweet grass side by "
             "side in the meadow, bumping heads happily.", "munching, happy bleats",
             retention=keep("little", "middle", extra=NOBODY)),
    # ---------------- act 4: Big Billy and the splash ----------------
    26: part(["big"], f"On {LOC['bridge']}, Big Billy crosses.",
             "Medium side view. Huge Big Billy stomps from left to right onto the bridge; the planks bend and shake "
             "under his heavy hooves and dust falls through the cracks.", "TRIP, TRAP, heavy thuds, creaking wood",
             retention=alone("big", extra=NOBODY)),
    27: say(27, ["troll"], f"In {LOC['under']}, the bridge shakes over the troll.",
            "Medium shot under the bridge. The planks above the troll's head shake and dust rains down on him; he "
            "jumps up, angry. [{c1}] He roars: {q}", UNDER, lead=0.8, retention=alone("troll", extra=NOBODY)),
    28: say(28, ["big"], f"On {LOC['bridge']}, Big Billy answers.",
            "Medium low-angle shot. Big Billy stands tall in the middle of the bridge, his enormous curly horns "
            "against the sky, and stamps one hoof. [{c1}] He booms: {q}", RIVER, lead=1.0,
            retention=alone("big", extra=NOBODY)),
    29: say(29, ["big", "troll"], f"On {LOC['bridge']}, the troll climbs up.",
            "Medium side two-shot. Big Billy stands on the bridge on the left; on the right, the troll climbs up "
            "over the edge of the planks, shaking his fist. [{c1}] The troll roars: {q}", UNDER, lead=0.8,
            retention=keep("big", "troll", extra=NOBODY)),
    30: say(30, ["big"], f"On {LOC['bridge']}, Big Billy dares him.",
            "Medium close-up. Big Billy lowers his head, scrapes one hoof on the planks and narrows his eyes. [{c1}] "
            "He says calmly: {q}", RIVER, lead=1.0, retention=alone("big", extra=NOBODY)),
    31: part(["big", "troll"], f"On {LOC['bridge']}, face to face.",
             "Medium wide side view on the bridge. Big Billy on the left lowers his great curly horns; the troll on "
             "the right stands on the planks with his fists up, both ready.", "a tense drumroll, the rushing river",
             retention=keep("big", "troll", extra=NOBODY)),
    32: part(["big", "troll"], f"On {LOC['bridge']}, Big Billy charges.",
             "Wide side view. Big Billy charges from left to right along the bridge and bumps the troll with his "
             "curly horns, and the troll flies up high into the air off the right side of the bridge, arms "
             "flailing.", "galloping hooves, a big thud, a yell", retention=keep("big", "troll", extra=NOBODY)),
    33: part(["troll"], f"In {LOC['river']}, the troll lands with a splash.",
             "Wide shot of the river beside the bridge: the troll falls from the sky and lands in the water with an "
             "enormous splash, sending up a fountain of spray.", "a falling whistle, an enormous SPLASH",
             retention=alone("troll", extra=NOBODY)),
    34: part(["troll"], f"In {LOC['river']}, the troll bobs away.",
             "Medium wide shot. The troll bobs along in the rushing river like a cork, only his head, potato nose "
             "and orange hair above the water, spinning slowly.", "rushing water, gurgling",
             retention=alone("troll", extra=NOBODY)),
    35: say(35, ["troll"], f"In {LOC['river']}, the troll calls for help.",
            "Medium close-up. The troll splashes and flails in the water, spitting out a fountain, his eyes wide and "
            "scared. [{c1}] He splutters: {q}", RIVER, lead=0.8, retention=alone("troll", extra=NOBODY)),
    # ---------------- act 5: kindness ----------------
    36: part(["big"], f"On {LOC['bridge']}, Big Billy stops.",
             "Medium shot. Big Billy starts to walk away towards the meadow, then stops, turns his head back towards "
             "the river and listens, his ears twitching.", "distant splashing, cries for help",
             retention=alone("big", extra=NOBODY)),
    37: say(37, ["big"], f"On {LOC['bank']}, Big Billy calls his brothers.",
            "Medium shot. Big Billy gallops down onto the riverbank and calls out towards the meadow. [{c1}] He "
            "calls: {q}", RIVER, lead=0.8, retention=alone("big", extra=NOBODY)),
    38: part(["little", "middle", "big"], f"On {LOC['bank']}, the goats hold out a branch.",
             f"Medium wide side view on the riverbank. {ROW}, hold one long branch together in their mouths, "
             "stretching it out over the rushing water towards the right.", "rushing water, straining grunts",
             retention=keep("little", "middle", "big", extra=SIZES + NOBODY)),
    39: part(["big", "troll"], f"On {LOC['bank']}, they pull the troll out.",
             "Medium side two-shot. Big Billy on the left pulls hard on the branch, and the dripping troll on the "
             "right climbs up out of the water onto the grassy bank.", "heave, ho, dripping, a big flop",
             retention=keep("big", "troll", extra=NOBODY)),
    40: say(40, ["troll"], f"On {LOC['bank']}, the troll is amazed.",
            "Medium close-up. The troll sits on the grass, soaking wet, water dripping from his potato nose, and "
            "blinks in surprise. [{c1}] He says: {q}", RIVER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    41: say(41, ["little", "troll"], f"On {LOC['bank']}, Little Billy asks why.",
            "Medium side two-shot. Tiny Little Billy on the left tilts his head kindly; the wet troll on the right "
            "sits hugging his knees. [{c1}] Little Billy asks: {q}", RIVER, lead=1.0,
            retention=keep("little", "troll", extra=NOBODY)),
    42: say(42, ["troll"], f"On {LOC['bank']}, the troll explains.",
            "Medium close-up. The troll looks down sadly, his tummy rumbling, and a big tear rolls down his potato "
            "nose. [{c1}] He sniffs: {q}", RIVER, lead=1.0, retention=alone("troll", extra=NOBODY)),
    43: say(43, ["middle", "troll"], f"On {LOC['bank']}, Middle Billy invites the troll.",
            "Medium side two-shot. Middle Billy on the left nods towards the meadow and smiles; the troll on the "
            "right looks up hopefully. [{c1}] Middle Billy says: {q}", RIVER, lead=1.0,
            retention=keep("middle", "troll", extra=NOBODY)),
    44: part(["little", "middle", "big", "troll"], f"In {LOC['meadow']}, a picnic together.",
             "Medium wide side view under an apple tree. From left to right: Little Billy, Middle Billy, Big Billy "
             "and the troll sit together in the meadow, the troll munching a big red apple and the goats eating "
             "grass, all smiling.", "munching, laughter, birds",
             retention=keep("little", "middle", "big", "troll", extra=SIZES + NOBODY)),
    45: say(45, ["troll"], f"In {LOC['meadow']}, the troll loves apples.",
            "Medium close-up. The troll bites into a juicy red apple, juice dribbling down his chin, and grins from "
            "ear to ear. [{c1}] He says happily: {q}", MEADOW, lead=1.0, retention=alone("troll", extra=NOBODY)),
    46: part(["troll"], f"On {LOC['bridge']}, the troll mends the bridge.",
             "Medium side view on the bridge in the morning sun. The troll, now smiling, hammers a new plank into the "
             "bridge and ties the rope railing tight.", "hammering, birdsong, the river",
             retention=alone("troll", extra=NOBODY)),
    47: say(47, ["troll", "little"], f"On {LOC['bridge']}, the troll helps Little Billy.",
            "Medium side two-shot on the bridge. The troll on the right waves cheerfully and points at a plank; "
            "Little Billy on the left trots across carefully. [{c1}] The troll calls: {q}", RIVER, lead=1.0,
            retention=keep("troll", "little", extra=NOBODY)),
    48: say(48, ["little"], f"On {LOC['bridge']}, Little Billy says thanks.",
            "Medium close-up. Little Billy turns and gives a big happy smile, his red bell jingling. [{c1}] He bleats: "
            "{q}", RIVER, lead=1.0, retention=alone("little", extra=NOBODY)),
    49: part(["little", "middle", "big"], f"In {LOC['meadow']}, the goats are happy.",
             f"Medium wide side view. {ROW}, munch the sweet green grass side by side in the sunny meadow, their "
             "tummies round and full.", "happy munching, bleats, birds",
             retention=keep("little", "middle", "big", extra=SIZES + NOBODY)),
    50: part(["troll", "little", "middle", "big"], f"Ending: sunset at {LOC['bridge']}.",
             "Wide side view at sunset. From left to right: the troll sits on the end of the bridge dangling his big "
             "feet over the water, and Little Billy, Middle Billy and Big Billy stand beside him, all watching the "
             "orange sky over the river.", "the river, evening birds, a happy sigh",
             retention=keep("troll", "little", "middle", "big", extra=SIZES + NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {RIVER: "river_bed", MEADOW: "meadow_bed", UNDER: "under_bed"})
SPOT = {}
SFX = {
    "river_bed": (24.0, "field recording of a rushing river in a green valley, birds, calm continuous ambience"),
    "meadow_bed": (24.0, "field recording of a sunny meadow, birdsong, buzzing bees, a gentle breeze, calm continuous "
                         "ambience"),
    "under_bed": (24.0, "field recording under a wooden bridge, water flowing over stones, slow drips, soft echo, "
                        "calm continuous ambience"),
}
MUSIC = {
    "theme": (92, "cheerful Norwegian folk children's music, fiddle, flute and acoustic guitar, three goats by a "
                  "river, storybook, instrumental, medium tempo"),
    "little": (72, "sneaky tiptoe children's music, pizzicato strings, bassoon and xylophone, a tiny goat crossing a "
                   "troll's bridge, storybook comedy, instrumental, medium tempo"),
    "middle": (64, "comic suspense children's music, bassoon, clarinet and pizzicato strings, a grumpy troll, "
                   "storybook comedy, instrumental, medium tempo"),
    "big": (88, "big brave children's music, brass, timpani and strings, a huge goat charges, a great splash, "
                "storybook adventure, instrumental, medium tempo"),
    "kind": (72, "warm kind children's music, cello, harp and soft strings, saving the troll from the river, "
                 "storybook, instrumental, slow tempo"),
    "friends": (68, "happy ending children's music, fiddle, flute and acoustic guitar, new friends on the bridge at "
                    "sunset, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "little": 11, "middle": 19, "big": 26, "kind": 36, "friends": 44}

POST = {
    "title": "The Three Billy Goats Gruff 🐐🌉 | Full Bedtime Story for Kids | Be Clever and Kind",
    "hook": ("Trip, trap, trip, trap! 🐐 Three hungry billy goats want to cross the bridge to the green meadow… but "
             "under the bridge lives a grumpy troll who wants to gobble them up! 👹 Little Billy and Middle Billy "
             "have a clever idea, and Big Billy has big curly horns. 💦\n"
             "A long 3D animated Norwegian folk tale with read-along English subtitles and a kind ending: the goats "
             "pull the troll out of the river, and he becomes their friend."),
    "lesson": "be clever and brave, and a little kindness can turn a grump into a friend.",
    "ages": "3–8",
    "based_on": ('Based on the Norwegian folk tale "The Three Billy Goats Gruff" (Asbjørnsen and Moe, public domain), '
                 "retold with original characters."),
    "chapters": {1: "Three hungry goats", 9: "The grumpy troll", 11: "Little Billy", 19: "Middle Billy",
                 26: "Big Billy", 36: "Saving the troll", 44: "New friends"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องแพะสามตัวกับยักษ์ใต้สะพาน ข้อคิด: ฉลาดและกล้าหาญ และความใจดีเปลี่ยนคนขี้หงุดหงิดให้เป็นเพื่อนได้"),
    "hashtags": ["threebillygoatsgruff", "bedtimestory", "kidsstory", "fairytale", "troll", "readalong"],
    "tags": ["the three billy goats gruff", "billy goats gruff story", "troll under the bridge", "fairy tales for "
             "kids", "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "แพะสามตัว"],
    "thumb": "the troll's head popping up over the bridge in front of tiny Little Billy (scene 13), big text "
             "\"TRIP TRAP!\"",
    "video": "the_three_billy_goats_gruff_tela.mp4",
}
