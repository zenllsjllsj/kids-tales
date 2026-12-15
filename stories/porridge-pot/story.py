"""Kids Tales — The Magic Porridge Pot, LONG version (~6:48, 50 parts). Brothers Grimm "Sweet Porridge" (public
domain), original characters. Comic and gentle for ages 3–7: Hannah and her mama are hungry; a kind old woman gives
Hannah a magic pot; Mama forgets the stop words and sweet porridge floods the whole little town; Hannah wades home and
stops it, and everyone eats their way home. Porridge is always thick, creamy and white; the town crowd stays off
screen (only the baker, one cat and one duck are seen). Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "mpp"
TITLE = "The Magic Porridge Pot"
SUBTITLE = "a tale by the Brothers Grimm"
MORAL = "Remember: listen carefully, remember what you learn, and always share what you have!"
OUT_NAME = "the_magic_porridge_pot"
NOTE = ("Grimm (Sweet Porridge), original characters. The porridge floods the town comically; Hannah says the stop "
        "words, and the whole town eats its way home.")
RISK = ["Porridge flowing (29–34, 40): thick creamy-white porridge like a slow river; keep it the same colour.",
        "Flood street shots (31, 33, 36): no people; only the baker (34–35, 48), one ginger cat and one white duck.",
        "Hannah wading (39–40): porridge up to her knees, then her tummy; side view."]

VOICES = {
    "HANNAH": ("en-GB-MaisieNeural", "-4%", "+0Hz", "anull"),                                      # brave girl
    "MOTHER": ("en-US-EmmaNeural", "-6%", "+0Hz", "anull"),                                        # her mama
    "OLDWOMAN": ("en-GB-LibbyNeural", "-18%", "+0Hz", "rubberband=pitch=0.84:formant=preserved"),  # kind old woman
    "BAKER": ("en-US-ChristopherNeural", "-6%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),  # town baker
}
COLOR = {"N": "&H0000D7FF", "HANNAH": "&H004060E0", "MOTHER": "&H00C080F0", "OLDWOMAN": "&H00F0C080",
         "BAKER": "&H00F0F0F0"}

LINES = [
    # act 1: an empty cupboard
    (1, "N", "Once upon a time, in a little town, there lived a girl named Hannah and her mama."),
    (2, "N", "They were very poor, and one day, there was nothing left to eat at all."),
    (3, "MOTHER", "The cupboard is empty, Hannah. Not even a crumb."),
    (4, "HANNAH", "Don't worry, Mama! I'll find some berries in the woods!"),
    (5, "N", "Hannah searched the woods, but all the berry bushes were bare."),
    (6, "N", "Then, by an old oak tree, she met a little old woman with a kind face."),
    (7, "OLDWOMAN", "Why so sad, my dear?"),
    (8, "HANNAH", "My mama and I have nothing to eat."),
    (9, "N", "The old woman smiled, and held out a little black cooking pot."),
    (10, "OLDWOMAN", "This is a magic pot. Listen carefully to the magic words."),
    # act 2: cook, little pot, cook
    (11, "OLDWOMAN", "Say, cook, little pot, cook, and it will make sweet porridge."),
    (12, "OLDWOMAN", "Then say, stop, little pot, stop, and it will stop."),
    (13, "HANNAH", "Thank you! I'll remember the magic words!"),
    (14, "N", "Hannah ran all the way home with the pot in her arms."),
    (15, "HANNAH", "Mama, look! Cook, little pot, cook!"),
    (16, "N", "The little pot bubbled, and bubbled, and filled up with warm, sweet porridge!"),
    (17, "MOTHER", "Goodness me! Porridge! Real porridge!"),
    (18, "HANNAH", "Stop, little pot, stop!"),
    (19, "N", "And the little pot stopped. They ate until their tummies were full."),
    (20, "N", "From then on, Hannah and her mama were never hungry again."),
    # act 3: Mama forgets
    (21, "N", "One morning, Hannah went to visit her grandma, on the other side of town."),
    (22, "HANNAH", "Bye, Mama! Remember the magic words!"),
    (23, "MOTHER", "Yes, yes, I know them!"),
    (24, "N", "Soon Mama felt hungry, so she put the little pot on the table."),
    (25, "MOTHER", "Cook, little pot, cook!"),
    (26, "N", "The pot bubbled, and filled up with sweet porridge. Mama ate a big bowlful."),
    (27, "N", "Then she wanted the pot to stop. But she could not remember the words!"),
    (28, "MOTHER", "Er... Enough, little pot! Halt, little pot! Please, little pot!"),
    (29, "N", "But the pot kept bubbling, and the porridge spilled over the top!"),
    (30, "N", "It ran across the table, onto the floor, and out of the door!"),
    # act 4: the porridge flood
    (31, "N", "The porridge oozed down the street, over the cobbles and round the corner."),
    (32, "MOTHER", "Stop! Whoa! Slow down, little pot!"),
    (33, "N", "It filled the street, then the next street, and then the whole town square!"),
    (34, "N", "The baker climbed onto his roof, and a cat climbed up a lamp post."),
    (35, "BAKER", "Help! Help! It's a porridge flood!"),
    (36, "N", "A duck paddled happily along the river of porridge. Quack, quack!"),
    (37, "N", "At Grandma's house, Hannah looked out of the window and gasped."),
    (38, "HANNAH", "Oh no! Mama forgot the magic words!"),
    (39, "N", "Hannah climbed out, and waded through the porridge, all the way home."),
    (40, "N", "The porridge was up to her knees, and then up to her tummy!"),
    # act 5: stop, little pot, stop
    (41, "N", "At last, she reached the little pot, still bubbling away."),
    (42, "HANNAH", "Stop, little pot, stop!"),
    (43, "N", "And just like that, the little pot stopped."),
    (44, "MOTHER", "Oh, Hannah! I'm so sorry I forgot!"),
    (45, "HANNAH", "That's all right, Mama. But how will everyone get home?"),
    (46, "N", "There was only one way. They would have to eat their way home!"),
    (47, "N", "So everyone in the town got a spoon, and ate, and ate, and ate."),
    (48, "BAKER", "Mmm! This is the tastiest flood I've ever had!"),
    (49, "N", "That night, nobody in the whole town was hungry."),
    (50, "N", "And Mama wrote the magic words on the little pot, so she would never forget again!"),
]

BOARDS = {
    "hannah": ("Hannah, an 8-year-old cartoon girl with two brown pigtails tied with red ribbons, rosy cheeks, a "
               "patched blue dress, a little white apron and brown boots, standing with a brave smile."),
    "mother": ("Mama, a slim kind cartoon mother with a messy brown bun, a green shawl over a patched brown dress "
               "and a white apron, standing with a warm smile."),
    "oldwoman": ("a little old cartoon woman with a wrinkled kind face, twinkly eyes, a long grey plait, a dark red "
                 "hooded cloak and a wooden walking stick, standing."),
    "baker": ("the baker, a round jolly cartoon man with a curly black moustache, a tall white chef's hat, a white "
              "jacket and a flour-dusted apron, standing."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "hannah": "Hannah, an 8-year-old cartoon girl with two brown pigtails with red ribbons and a patched blue dress",
    "mother": "Mama, a slim cartoon mother with a messy brown bun, a green shawl and a patched brown dress",
    "oldwoman": "a little old cartoon woman with a long grey plait and a dark red hooded cloak",
    "baker": "the baker, a round cartoon man with a curly black moustache, a tall white chef's hat and a white jacket",
}
SHORTD = {"hannah": "Hannah with the brown pigtails", "mother": "Mama in the green shawl",
          "oldwoman": "the old woman in the red cloak", "baker": "the baker in the white hat"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

POT = "a little round black iron cooking pot"
PORRIDGE = " The porridge is thick, creamy and white, like a slow river."
NOPEOPLE = " No other people anywhere."
LOC = {
    "town": ("a little old town of crooked timbered houses with red roofs and a cobbled street, sunny morning, no "
             "signs or words"),
    "kitchen": ("Hannah's small cottage kitchen: a bare wooden table, an empty cupboard with open doors, a little "
                "stove and a window with patched curtains"),
    "woods": "a quiet autumn wood with bare berry bushes and a huge old oak tree",
    "square": "the little town square with a stone fountain and a lamp post, surrounded by timbered houses",
    "grandma": "a window in Grandma's cottage on the other side of the town, flower boxes on the sill",
}
TOWN, HOME, WOODS = "town ambience", "home ambience", "woods ambience"

PARTS = {
    # ---------------- act 1: an empty cupboard ----------------
    1: part([], f"Opening: {LOC['town']}.",
            "Wide establishing shot, slow push-in down the cobbled street of the little old town, crooked timbered "
            "houses with red roofs, smoke curling from the chimneys.", "birds, a church bell, a breeze",
            retention=EMPTY + NOPEOPLE),
    2: part(["hannah", "mother"], f"In {LOC['kitchen']}, an empty cupboard.",
            "Medium side two-shot. Hannah on the left and Mama on the right look into the empty cupboard with its "
            "doors wide open; there is nothing on the shelves.", "a creaking cupboard door, a rumbling tummy",
            retention=keep("hannah", "mother", extra=NOBODY)),
    3: say(3, ["mother"], f"In {LOC['kitchen']}, Mama is worried.",
           "Medium close-up. Mama holds up an empty bread tin, turns it upside down and shakes it; nothing falls "
           "out. [{c1}] She sighs: {q}", HOME, lead=1.0, retention=alone("mother", extra=NOBODY)),
    4: say(4, ["hannah", "mother"], f"In {LOC['kitchen']}, Hannah has a plan.",
           "Medium side two-shot. Hannah on the left grabs a little basket and smiles bravely; Mama on the right "
           "smiles back. [{c1}] Hannah says: {q}", HOME, lead=1.0, retention=keep("hannah", "mother", extra=NOBODY)),
    5: part(["hannah"], f"In {LOC['woods']}, bare bushes.",
            "Medium side view. Hannah walks from left to right through the autumn wood with her empty basket, "
            "checking bush after bush; there are no berries anywhere.", "crunching leaves, a sad sigh",
            retention=alone("hannah", extra=NOBODY)),
    6: part(["oldwoman"], f"In {LOC['woods']}, the old woman by the oak.",
            "Medium shot. The little old woman in the red hooded cloak stands under the huge old oak tree, leaning "
            "on her walking stick, smiling kindly.", "rustling leaves, a soft chime",
            retention=alone("oldwoman", extra=NOBODY)),
    7: say(7, ["oldwoman", "hannah"], f"In {LOC['woods']}, the old woman asks.",
           "Medium side two-shot under the oak. The old woman on the left tilts her head kindly; Hannah on the right "
           "holds her empty basket. [{c1}] The old woman asks: {q}", WOODS, lead=1.0,
           retention=keep("oldwoman", "hannah", extra=NOBODY)),
    8: say(8, ["hannah"], f"In {LOC['woods']}, Hannah explains.",
           "Medium close-up. Hannah looks down at her empty basket, her pigtails drooping. [{c1}] She says quietly: "
           "{q}", WOODS, lead=1.0, retention=alone("hannah", extra=NOBODY)),
    9: part(["oldwoman"], f"In {LOC['woods']}, the little black pot.",
            f"Medium close-up. The old woman holds out {POT} in both hands towards the camera, smiling.",
            "a soft magical chime", retention=alone("oldwoman", extra=NOBODY)),
    10: say(10, ["oldwoman"], f"In {LOC['woods']}, listen carefully.",
            "Medium close-up. The old woman leans in close and lifts one finger, her eyes twinkling. [{c1}] She "
            "whispers: {q}", WOODS, lead=1.0, retention=alone("oldwoman", extra=NOBODY)),
    # ---------------- act 2: cook, little pot, cook ----------------
    11: say(11, ["oldwoman"], f"In {LOC['woods']}, the cooking words.",
            "Medium close-up. The old woman taps the little black pot gently with her walking stick. [{c1}] She "
            "says: {q}", WOODS, lead=1.0, retention=alone("oldwoman", extra=NOBODY)),
    12: say(12, ["oldwoman"], f"In {LOC['woods']}, the stopping words.",
            "Medium close-up. The old woman holds up one hand flat, like a stop sign, and nods slowly. [{c1}] She "
            "says: {q}", WOODS, lead=1.0, retention=alone("oldwoman", extra=NOBODY)),
    13: say(13, ["hannah"], f"In {LOC['woods']}, Hannah says thank you.",
            f"Medium shot. Hannah hugs {POT} to her chest and smiles from ear to ear. [{{c1}}] She says: {{q}}",
            WOODS, lead=1.0, retention=alone("hannah", extra=NOBODY)),
    14: part(["hannah"], f"In {LOC['town']}, Hannah runs home.",
             f"Wide side view. Hannah runs from left to right along the cobbled street, holding {POT} in her arms, "
             "her pigtails flying.", "running footsteps, birds", retention=alone("hannah", extra=NOPEOPLE)),
    15: say(15, ["hannah", "mother"], f"In {LOC['kitchen']}, the first magic words.",
            f"Medium side two-shot at the table. Hannah on the left puts {POT} on the table; Mama on the right "
            "watches, puzzled. [{c1}] Hannah says: {q}", HOME, lead=1.0,
            retention=keep("hannah", "mother", extra=NOBODY)),
    16: part([], f"In {LOC['kitchen']}, the pot bubbles.",
             "Close shot of the little black pot on the table: it starts to bubble and steam all by itself, and "
             "warm creamy-white porridge rises up to the brim.", "bubbling, a magical shimmer",
             retention=EMPTY + " Only the pot and the porridge move." + NOBODY),
    17: say(17, ["mother"], f"In {LOC['kitchen']}, Mama is amazed.",
            "Medium close-up. Mama clasps her hands to her cheeks, sniffs the sweet steam and laughs with joy. "
            "[{c1}] She gasps: {q}", HOME, lead=1.0, retention=alone("mother", extra=NOBODY)),
    18: say(18, ["hannah"], f"In {LOC['kitchen']}, the stop words.",
            "Medium shot. Hannah holds up one hand towards the bubbling pot and says the words carefully. [{c1}] "
            "She says: {q}", HOME, lead=1.0, retention=alone("hannah", extra=NOBODY)),
    19: part(["hannah", "mother"], f"In {LOC['kitchen']}, full tummies.",
             "Medium side two-shot at the table. Hannah on the left and Mama on the right eat bowls of porridge "
             "with wooden spoons, smiling, and pat their full tummies.", "spoons clinking, happy mmms",
             retention=keep("hannah", "mother", extra=NOBODY)),
    20: part(["hannah", "mother"], f"In {LOC['kitchen']}, never hungry again.",
             "Medium side two-shot in the evening lamplight. Hannah on the left and Mama on the right sit by the "
             "stove, laughing; the little black pot sits on the shelf.", "a crackling stove, laughter",
             retention=keep("hannah", "mother", extra=NOBODY)),
    # ---------------- act 3: Mama forgets ----------------
    21: part(["hannah"], f"In {LOC['town']}, Hannah sets off.",
             "Medium side view in the morning. Hannah puts on her coat at the cottage door and skips off from left "
             "to right with a little basket of flowers for Grandma.", "a door, skipping steps, birds",
             retention=alone("hannah", extra=NOPEOPLE)),
    22: say(22, ["hannah"], f"In {LOC['town']}, Hannah reminds Mama.",
            "Medium shot. Hannah turns back and waves, her pigtails swinging. [{c1}] She calls: {q}", TOWN, lead=1.0,
            retention=alone("hannah", extra=NOPEOPLE)),
    23: say(23, ["mother"], f"At the cottage door, Mama waves.",
            "Medium shot at the cottage door. Mama waves her hand airily, already turning back inside. [{c1}] She "
            "calls: {q}", TOWN, lead=1.0, retention=alone("mother", extra=NOBODY)),
    24: part(["mother"], f"In {LOC['kitchen']}, Mama gets the pot.",
             "Medium shot. Mama's tummy rumbles; she takes the little black pot down from the shelf and puts it on "
             "the table with a smile.", "a rumbling tummy, a clunk", retention=alone("mother", extra=NOBODY)),
    25: say(25, ["mother"], f"In {LOC['kitchen']}, Mama says the words.",
            "Medium close-up. Mama points at the pot and says the words proudly. [{c1}] She says: {q}", HOME,
            lead=1.0, retention=alone("mother", extra=NOBODY)),
    26: part(["mother"], f"In {LOC['kitchen']}, a big bowlful.",
             "Medium shot. Mama eats a big bowl of porridge at the table, smiling with her eyes closed, while the "
             "pot keeps bubbling beside her.", "happy eating, bubbling", retention=alone("mother", extra=NOBODY)),
    27: part(["mother"], f"In {LOC['kitchen']}, she can't remember.",
             "Medium close-up. Mama looks up at the still-bubbling pot, opens her mouth, then freezes and scratches "
             "her head, trying to remember.", "bubbling, a worried hmm", retention=alone("mother", extra=NOBODY)),
    28: say(28, ["mother"], f"In {LOC['kitchen']}, the wrong words.",
            "Medium shot. Mama waves her hands at the pot, trying word after word, getting more and more flustered. "
            "[{c1}] She cries: {q}", HOME, lead=0.8, retention=alone("mother", extra=NOBODY)),
    29: part([], f"In {LOC['kitchen']}, it spills over.",
             "Close shot of the little black pot: thick creamy-white porridge bubbles up over the brim and pours down "
             "its sides onto the table." + PORRIDGE, "glooping, bubbling",
             retention=EMPTY + " Only the pot and the porridge move." + NOBODY),
    30: part([], f"In {LOC['kitchen']}, out of the door.",
             "Wide low shot of the kitchen: a river of creamy-white porridge flows off the table, across the floor "
             "and out through the open cottage door." + PORRIDGE, "glooping, a big slurp",
             retention=EMPTY + NOBODY),
    # ---------------- act 4: the porridge flood ----------------
    31: part([], f"In {LOC['town']}, down the street.",
             "Wide shot of the cobbled street: a slow river of creamy-white porridge oozes down the street and round "
             "the corner, covering the cobbles." + PORRIDGE, "glooping, a church bell",
             retention=EMPTY + NOPEOPLE),
    32: say(32, ["mother"], f"At the cottage door, Mama chases the porridge.",
            "Medium shot. Mama stands in the doorway, ankle-deep in porridge, waving her apron at it. [{c1}] She "
            "shouts: {q}", TOWN, lead=0.8, retention=alone("mother", extra=PORRIDGE + NOBODY)),
    33: part([], f"In {LOC['square']}, the porridge fills the square.",
             "Wide high shot of the town square: creamy-white porridge pours in from every street and fills it up "
             "around the stone fountain like a lake." + PORRIDGE, "glooping, splashing fountain",
             retention=EMPTY + NOPEOPLE),
    34: part(["baker"], f"In {LOC['town']}, the baker on his roof.",
             "Medium shot. The baker sits on the red roof of his bakery holding a loaf of bread, his chef's hat "
             "wobbling; below him the street is full of porridge, and a ginger cat clings to the top of a lamp "
             "post nearby." + PORRIDGE, "a cat meowing, glooping",
             retention=alone("baker", extra=" The only animal is one ginger cat on the lamp post." + NOBODY)),
    35: say(35, ["baker"], f"On the roof, the baker shouts.",
            "Medium close-up. The baker waves his loaf of bread in the air from the rooftop. [{c1}] He shouts: {q}",
            TOWN, lead=0.8, retention=alone("baker", extra=NOBODY)),
    36: part([], f"In {LOC['town']}, a happy duck.",
             "Medium shot. One white duck paddles happily along the street on the river of creamy-white porridge, "
             "dipping its beak in for a taste." + PORRIDGE, "quack, quack, glooping",
             retention="The only character is one white duck." + NOPEOPLE),
    37: part(["hannah"], f"At {LOC['grandma']}, Hannah sees the flood.",
             "Medium shot. Hannah looks out of Grandma's window, sees the street full of porridge and gasps, both "
             "hands on her cheeks.", "a gasp, distant glooping", retention=alone("hannah", extra=NOBODY)),
    38: say(38, ["hannah"], f"At {LOC['grandma']}, Hannah knows.",
            "Medium close-up at the window. Hannah's eyes go wide and she slaps her forehead. [{c1}] She cries: {q}",
            TOWN, lead=0.8, retention=alone("hannah", extra=NOBODY)),
    39: part(["hannah"], f"In {LOC['town']}, Hannah wades home.",
             "Wide side view. Hannah wades from left to right through the creamy-white porridge in the street, "
             "pushing forward with her arms, porridge up to her knees." + PORRIDGE, "squelching, glooping",
             retention=alone("hannah", extra=NOPEOPLE)),
    40: part(["hannah"], f"In {LOC['town']}, up to her tummy.",
             "Medium side view. Hannah keeps wading from left to right, the porridge now up to her tummy, holding "
             "her pigtails up out of it with a determined face." + PORRIDGE, "squelching, puffing",
             retention=alone("hannah", extra=NOPEOPLE)),
    # ---------------- act 5: stop, little pot, stop ----------------
    41: part([], f"In {LOC['kitchen']}, still bubbling.",
             "Close shot of the little black pot on the porridge-covered table, still bubbling away and pouring "
             "out more creamy-white porridge." + PORRIDGE, "bubbling, glooping",
             retention=EMPTY + " Only the pot and the porridge move." + NOBODY),
    42: say(42, ["hannah"], f"In {LOC['kitchen']}, the magic words.",
            "Medium shot. Hannah, covered in porridge up to her tummy, points straight at the pot and says the "
            "words loud and clear. [{c1}] She shouts: {q}", HOME, lead=0.8,
            retention=alone("hannah", extra=NOBODY)),
    43: part([], f"In {LOC['kitchen']}, the pot stops.",
             "Close shot of the little black pot: the bubbling stops, the steam fades and the last drop of porridge "
             "slides slowly down its side.", "a last blop, silence, a tiny ding",
             retention=EMPTY + NOBODY),
    44: say(44, ["mother", "hannah"], f"In {LOC['kitchen']}, Mama says sorry.",
            "Medium side two-shot. Mama on the left, porridge in her hair, hugs Hannah on the right. [{c1}] Mama "
            "says: {q}", HOME, lead=1.0, retention=keep("mother", "hannah", extra=NOBODY)),
    45: say(45, ["hannah", "mother"], f"In {LOC['kitchen']}, how will everyone get home?",
            "Medium side two-shot. Hannah on the left smiles and pats Mama's hand, then looks out of the door at the "
            "porridge-filled street; Mama on the right looks too. [{c1}] Hannah says: {q}", HOME, lead=1.0,
            retention=keep("hannah", "mother", extra=NOBODY)),
    46: part(["hannah"], f"In {LOC['town']}, Hannah's idea.",
             "Medium close-up at the cottage door. Hannah holds up a big wooden spoon and grins.",
             "a funny ding, a giggle", retention=alone("hannah", extra=NOBODY)),
    47: part(["hannah", "mother", "baker"], f"In {LOC['town']}, eating their way home.",
             "Medium wide side view of the porridge-filled street. From left to right, Hannah, Mama and the baker "
             "sit on a doorstep eating the porridge with big wooden spoons, laughing." + PORRIDGE,
             "happy slurping, laughter, spoons", retention=keep("hannah", "mother", "baker", extra=NOPEOPLE)),
    48: say(48, ["baker"], f"In {LOC['town']}, the baker loves it.",
            "Medium close-up. The baker, with porridge on his moustache, licks his spoon and rubs his round tummy. "
            "[{c1}] He laughs: {q}", TOWN, lead=1.0, retention=alone("baker", extra=NOBODY)),
    49: part([], f"At night, {LOC['town']}.",
             "Wide shot of the little town at night: the streets are clean again, the windows glow warmly, and the "
             "moon shines over the red roofs.", "crickets, a happy sigh, a church bell",
             retention=EMPTY + NOPEOPLE),
    50: part(["hannah", "mother"], f"Ending: {LOC['kitchen']} at night.",
             "Medium side two-shot by lamplight. Mama on the left paints letters on the little black pot with a "
             "brush; Hannah on the right holds the lamp and giggles.", "a crackling stove, giggles",
             retention=keep("mother", "hannah", extra=" The letters are just painted squiggles." + NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {TOWN: "town_bed", HOME: "home_bed", WOODS: "woods_bed"})
SPOT = {}
SFX = {
    "town_bed": (24.0, "field recording of a quiet old town street, distant birds, a far church bell, calm "
                       "continuous ambience"),
    "home_bed": (24.0, "field recording of a small cottage kitchen, a gently crackling stove, calm continuous "
                       "ambience"),
    "woods_bed": (24.0, "field recording of a quiet autumn wood, rustling leaves, soft birdsong, calm continuous "
                        "ambience"),
}
MUSIC = {
    "hungry": (92, "gentle hopeful children's music, solo flute, harp and soft strings, a poor girl meets a kind old "
                   "woman in the woods, storybook, instrumental, slow tempo"),
    "magic": (88, "warm magical children's music, celesta, glockenspiel and pizzicato strings, a pot of sweet "
                  "porridge, storybook, instrumental, medium tempo"),
    "forget": (88, "comic flustered children's music, bassoon, clarinet and pizzicato strings, a mama who forgets "
                   "the magic words, storybook comedy, instrumental, medium tempo"),
    "flood": (88, "big silly children's music, tuba, xylophone, slide whistle and strings, porridge floods the town, "
                  "storybook comedy, instrumental, fast tempo"),
    "stop": (48, "triumphant children's music, brass and strings, a brave girl says the magic words, storybook, "
                 "instrumental, medium tempo"),
    "party": (52, "happy cosy ending children's music, accordion, glockenspiel and acoustic guitar, everyone eats "
                  "their way home, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"hungry": 1, "magic": 11, "forget": 21, "flood": 31, "stop": 41, "party": 46}

POST = {
    "title": "The Magic Porridge Pot 🍲✨ | Full Bedtime Story for Kids | Remember the Magic Words!",
    "hook": ("\"Cook, little pot, cook!\" 🍲 Hannah gets a magic pot that makes warm, sweet porridge… and \"Stop, "
             "little pot, stop!\" makes it stop. But one day Mama forgets the magic words, and the porridge doesn't "
             "stop… it fills the kitchen, the street and the WHOLE TOWN! 😂\n"
             "A long 3D animated Grimm fairy tale with read-along English subtitles: a funny porridge flood, a brave "
             "girl, and a whole town eating its way home."),
    "lesson": "listen carefully, remember what you learn, and always share what you have.",
    "ages": "3–7",
    "based_on": ('Based on the Brothers Grimm fairy tale "Sweet Porridge" (public domain), retold with original '
                 "characters."),
    "chapters": {1: "An empty cupboard", 6: "The kind old woman", 11: "Cook, little pot, cook!", 21: "Mama forgets",
                 31: "The porridge flood", 41: "Stop, little pot, stop!", 46: "Eating our way home"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องหม้อโจ๊กวิเศษ ข้อคิด: ตั้งใจฟัง จำสิ่งที่เรียนรู้ และแบ่งปันสิ่งที่เรามี"),
    "hashtags": ["themagicporridgepot", "bedtimestory", "kidsstory", "grimmfairytales", "magicwords", "readalong"],
    "tags": ["the magic porridge pot", "magic porridge pot story", "sweet porridge grimm", "grimm fairy tales for "
             "kids", "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "หม้อโจ๊กวิเศษ"],
    "thumb": "the porridge river flowing down the town street with the duck paddling and the baker on his roof "
             "(scenes 34 + 36), big text \"STOP, LITTLE POT!\"",
    "video": "the_magic_porridge_pot_tela.mp4",
}
