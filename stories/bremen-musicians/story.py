"""Kids Tales — The Bremen Town Musicians, LONG version (~6:48, 50 parts). Brothers Grimm (public domain), original
characters. Gentle for ages 3–8: four old animals nobody wants any more set off to be musicians; their "four-headed
monster" song scares three silly robbers out of a forest house (nobody is hurt); the friends give the stolen gold
back to Bremen and play at the town festival. The town crowd stays off screen; no signs. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "btm"
TITLE = "The Bremen Town Musicians"
SUBTITLE = "a tale by the Brothers Grimm"
MORAL = "Remember: everyone has something special to give, no matter how old, and friends are stronger together!"
OUT_NAME = "the_bremen_town_musicians"
NOTE = ("Grimm, original characters. The robbers just run away scared, nobody is hurt; the friends return the stolen "
        "gold and play at the Bremen festival.")
RISK = ["The animal tower (31–35): side view, donkey at the bottom, dog on his back, cat on the dog, rooster on the "
        "cat's head; may need re-rolls.",
        "Four animals walking (19–20): side view, left to right, donkey / dog / cat / rooster; exact count.",
        "Three robbers (26, 36–37): side view, chief in the middle; exact count.",
        "Festival (46–49): the crowd stays off screen; bunting and lanterns only, no signs."]

VOICES = {
    "DUSTY": ("en-US-GuyNeural", "-14%", "+0Hz", "rubberband=pitch=0.86:formant=preserved"),       # old donkey
    "RUFUS": ("en-GB-RyanNeural", "-8%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),       # old hound
    "MITZI": ("en-US-AriaNeural", "-8%", "+0Hz", "rubberband=pitch=1.06:formant=shifted"),         # proud cat
    "ROCCO": ("en-US-EricNeural", "+0%", "+0Hz", "rubberband=pitch=1.15:formant=shifted"),         # loud rooster
    "ROBBER": ("en-US-ChristopherNeural", "-8%", "+0Hz", "rubberband=pitch=0.88:formant=preserved"),  # robber chief
}
COLOR = {"N": "&H0000D7FF", "DUSTY": "&H00C0C0C0", "RUFUS": "&H0060A0D0", "MITZI": "&H00F0A0C0",
         "ROCCO": "&H004040E0", "ROBBER": "&H00808080"}

LINES = [
    # act 1: the donkey and the dog
    (1, "N", "Once upon a time, on a farm, there lived an old grey donkey named Dusty."),
    (2, "N", "For many years, Dusty had carried heavy sacks of grain to the mill."),
    (3, "N", "But now his legs were tired, and the farmer said he was too old to work."),
    (4, "DUSTY", "Too old? Hmph! I may be old, but I can still sing!"),
    (5, "N", "So Dusty set off down the long road to the town of Bremen."),
    (6, "DUSTY", "I'll be a famous musician in Bremen! Hee-haw!"),
    (7, "N", "On the way, he met an old hound dog, lying sadly by the road."),
    (8, "RUFUS", "I'm too slow to go hunting now. Nobody wants me."),
    (9, "DUSTY", "Come with me to Bremen! You can play the drums!"),
    (10, "RUFUS", "Woof! A musician? Why not!"),
    # act 2: the cat and the rooster
    (11, "N", "Down the road, they found a cat with a face as long as a rainy day."),
    (12, "MITZI", "I'm too old to catch mice, so I have nowhere to go."),
    (13, "DUSTY", "Come with us! You can sing the high notes!"),
    (14, "MITZI", "Meow! I do have a lovely voice!"),
    (15, "N", "Then they passed a farmyard gate, where a rooster was crowing with all his might."),
    (16, "ROCCO", "Cock-a-doodle-doo! I crow every morning, but nobody listens!"),
    (17, "RUFUS", "Then come and crow with us! We're going to be musicians!"),
    (18, "ROCCO", "Cock-a-doodle-yes! Wait for me!"),
    (19, "N", "So the four friends walked on together: the donkey, the dog, the cat and the rooster."),
    (20, "N", "They practised as they went. Hee-haw! Woof! Meow! Cock-a-doodle-doo!"),
    # act 3: the house in the forest
    (21, "N", "But Bremen was far away, and night fell in a deep, dark forest."),
    (22, "MITZI", "I'm cold, and my paws are so tired."),
    (23, "N", "Rocco flew to the top of a tall tree to look around."),
    (24, "ROCCO", "I see a light! There's a little house over there!"),
    (25, "N", "The friends crept up to the house, and Dusty peeked through the window."),
    (26, "N", "Inside, three greedy robbers sat around a table piled with food and stolen gold."),
    (27, "ROBBER", "Ha ha! Tomorrow we'll steal even more from the people of Bremen!"),
    (28, "DUSTY", "Robbers! And look at all that lovely food!"),
    (29, "RUFUS", "We need a plan to scare them away."),
    (30, "MITZI", "I know! Let's give them a concert they'll never forget!"),
    # act 4: the concert
    (31, "N", "Dusty stood under the window, and Rufus climbed onto Dusty's back."),
    (32, "N", "Mitzi climbed onto Rufus, and Rocco flew up onto Mitzi's head."),
    (33, "DUSTY", "One, two, three... sing!"),
    (34, "N", "Hee-haw! Woof! Meow! Cock-a-doodle-doo! All at once!"),
    (35, "N", "Then they tumbled in through the window with a tremendous crash!"),
    (36, "ROBBER", "A monster! A four-headed monster! Run!"),
    (37, "N", "The robbers ran out of the door and far, far away into the forest."),
    (38, "N", "The four friends ate a wonderful supper, and then settled down to sleep."),
    (39, "N", "Dusty slept in the yard, Rufus by the door, Mitzi by the fire, and Rocco on the roof."),
    (40, "N", "But later that night, the robber chief crept back to the dark house..."),
    # act 5: the festival
    (41, "N", "In the dark, he saw two eyes glowing by the fire."),
    (42, "N", "Mitzi hissed! Rufus barked! Dusty brayed! And Rocco crowed!"),
    (43, "ROBBER", "Aaah! The house is full of monsters! I'm never coming back!"),
    (44, "N", "The next morning, the friends found the robbers' bag of stolen gold."),
    (45, "DUSTY", "This belongs to the people of Bremen. Let's take it back!"),
    (46, "N", "The people of Bremen were so happy that they asked the friends to play at the town festival."),
    (47, "N", "Hee-haw! Woof! Meow! Cock-a-doodle-doo! Everyone clapped and cheered."),
    (48, "ROCCO", "They're listening to us! Cock-a-doodle-doo!"),
    (49, "MITZI", "Who says we're too old? We're the Bremen Town Musicians!"),
    (50, "N", "Then the four friends went home to their cosy forest house, and made music happily ever after."),
]

BOARDS = {
    "dusty": ("Dusty, an old grey cartoon donkey with long floppy ears, a white muzzle, a shaggy dark mane, a few "
              "grey whiskers and a red scarf, standing on four legs, no other clothes."),
    "rufus": ("Rufus, an old brown-and-tan cartoon hound dog with very long droopy ears, sad kind eyes, a grey muzzle "
              "and a worn blue collar, standing on four legs, no clothes."),
    "mitzi": ("Mitzi, an elegant old cartoon tabby cat with orange and cream stripes, big green eyes and a pink bow "
              "on her neck, standing on four legs, no other clothes."),
    "rocco": ("Rocco, a proud cartoon rooster with shiny red and gold feathers, a big red comb, a green-black tail "
              "and yellow legs, standing, no clothes."),
    "chief": ("the robber chief, a tall thin silly cartoon robber with a long black moustache, a black eye mask, a "
              "floppy black hat and a black-and-white striped shirt, standing."),
    "bigrobber": ("a big round silly cartoon robber with a bald head, a red bandana, a black eye mask and a "
                  "black-and-white striped shirt, standing."),
    "smallrobber": ("a short skinny silly cartoon robber with a grey woolly cap, a black eye mask and a "
                    "black-and-white striped shirt, standing."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "dusty": "Dusty, an old grey cartoon donkey with long floppy ears and a red scarf, no other clothes",
    "rufus": "Rufus, an old brown-and-tan cartoon hound dog with long droopy ears and a blue collar, no clothes",
    "mitzi": "Mitzi, an old orange-and-cream tabby cartoon cat with a pink bow, no other clothes",
    "rocco": "Rocco, a proud cartoon rooster with red and gold feathers and a big red comb, no clothes",
    "chief": ("the robber chief, a tall thin cartoon robber with a long black moustache, a black eye mask, a floppy "
              "black hat and a striped shirt"),
    "bigrobber": "a big round cartoon robber with a red bandana, a black eye mask and a striped shirt",
    "smallrobber": "a short skinny cartoon robber with a grey woolly cap, a black eye mask and a striped shirt",
}
SHORTD = {"dusty": "Dusty the grey donkey", "rufus": "Rufus the brown hound", "mitzi": "Mitzi the tabby cat",
          "rocco": "Rocco the rooster", "chief": "the tall robber chief in the floppy hat",
          "bigrobber": "the big robber in the red bandana", "smallrobber": "the small robber in the grey cap"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

FOUR = ("From left to right: Dusty the grey donkey, Rufus the brown hound, Mitzi the tabby cat and Rocco the "
        "rooster")
TOWER = ("Side view under the lit window of the little house: Dusty the donkey stands at the bottom, Rufus the hound "
         "stands on Dusty's back, Mitzi the cat stands on Rufus's back, and Rocco the rooster stands on Mitzi's head")
ROBBERS = ("From left to right: the small robber in the grey cap, the tall robber chief in the floppy hat, and the "
           "big robber in the red bandana")
LOC = {
    "farm": "a farmyard with a red barn and a stone mill, morning",
    "road": "a long dusty country road between green fields and poplar trees",
    "gate": "a wooden farmyard gate beside the country road",
    "forest": "a deep dark forest at night, tall trees and a big round moon",
    "house": ("a little wooden house in the forest at night, golden light in one window, a crooked chimney, no "
              "signs"),
    "inside": ("the robbers' room inside the little forest house: a long wooden table piled with roast chicken, "
               "bread, pies and heaps of gold coins, a fireplace, candles"),
    "square": ("a festival stage in a cobbled old town square in the evening, colourful bunting, paper lanterns "
               "and timbered houses, no signs or words"),
}
ROAD, FOREST, HOUSE, TOWN = "road ambience", "forest ambience", "house ambience", "festival ambience"

PARTS = {
    # ---------------- act 1: the donkey and the dog ----------------
    1: part(["dusty"], f"Opening: {LOC['farm']}, Dusty the old donkey.",
            "Wide establishing shot of the farmyard with a red barn and a stone mill; old Dusty the grey donkey "
            "stands by the barn, swishing his tail in the morning sun.", "a cockerel, birds, a distant mill wheel",
            retention=alone("dusty", extra=NOBODY)),
    2: part(["dusty"], f"At {LOC['farm']}, carrying sacks.",
            "Medium side view. Dusty walks slowly from left to right towards the stone mill with two heavy sacks of "
            "grain on his back, puffing.", "slow hooves, puffing, the mill wheel",
            retention=alone("dusty", extra=NOBODY)),
    3: part(["dusty"], f"At {LOC['farm']}, too old to work.",
            "Medium close-up. Dusty stands by the barn door without his sacks, his long ears drooping and his eyes "
            "sad, as a straw hat is hung on a nail by the door.", "a sad sigh, birds",
            retention=alone("dusty", extra=" No people are seen." + NOBODY)),
    4: say(4, ["dusty"], f"At {LOC['farm']}, Dusty won't give up.",
           "Medium shot. Dusty lifts his head, his ears spring up, and he stamps one hoof proudly. [{c1}] He says: "
           "{q}", ROAD, lead=1.0, retention=alone("dusty", extra=NOBODY)),
    5: part(["dusty"], f"On {LOC['road']}, Dusty sets off.",
            "Wide side view. Dusty trots from left to right along the long dusty road between the poplar trees, his "
            "red scarf fluttering.", "trotting hooves, birds", retention=alone("dusty", extra=NOBODY)),
    6: say(6, ["dusty"], f"On {LOC['road']}, Dusty's dream.",
           "Medium shot. Dusty throws back his head and brays a song to the sky, eyes closed happily. [{c1}] He "
           "sings: {q}", ROAD, lead=1.0, retention=alone("dusty", extra=NOBODY)),
    7: part(["rufus"], f"On {LOC['road']}, Rufus by the road.",
            "Medium shot. Rufus the old brown hound lies by the side of the road with his chin on his paws, his long "
            "ears flat on the ground, looking sad.", "a sad whine, wind", retention=alone("rufus", extra=NOBODY)),
    8: say(8, ["rufus", "dusty"], f"On {LOC['road']}, Rufus is sad.",
           "Medium side two-shot. Rufus on the left lifts his head slowly; Dusty on the right leans down to listen. "
           "[{c1}] Rufus sighs: {q}", ROAD, lead=1.0, retention=keep("rufus", "dusty", extra=NOBODY)),
    9: say(9, ["dusty", "rufus"], f"On {LOC['road']}, Dusty invites Rufus.",
           "Medium side two-shot. Dusty on the left nudges Rufus with his nose and grins; Rufus on the right sits "
           "up. [{c1}] Dusty says: {q}", ROAD, lead=1.0, retention=keep("dusty", "rufus", extra=NOBODY)),
    10: say(10, ["rufus"], f"On {LOC['road']}, Rufus says yes.",
            "Medium shot. Rufus jumps up, his tail wagging, and drums his front paws on a tree stump. [{c1}] He "
            "barks: {q}", ROAD, lead=1.0, retention=alone("rufus", extra=NOBODY)),
    # ---------------- act 2: the cat and the rooster ----------------
    11: part(["mitzi"], f"On {LOC['road']}, Mitzi on a wall.",
             "Medium shot. Mitzi the tabby cat sits alone on a low stone wall by the road with a long, gloomy face, "
             "her tail hanging down.", "a sad meow, wind", retention=alone("mitzi", extra=NOBODY)),
    12: say(12, ["mitzi"], f"On {LOC['road']}, Mitzi has nowhere to go.",
            "Medium close-up. Mitzi sighs and dabs one eye with her paw, her pink bow drooping. [{c1}] She says: {q}",
            ROAD, lead=1.0, retention=alone("mitzi", extra=NOBODY)),
    13: say(13, ["dusty", "mitzi"], f"On {LOC['road']}, Dusty invites Mitzi.",
            "Medium side two-shot by the wall. Dusty on the left bows his head politely; Mitzi on the right looks "
            "up, interested. [{c1}] Dusty says: {q}", ROAD, lead=1.0,
            retention=keep("dusty", "mitzi", extra=NOBODY)),
    14: say(14, ["mitzi"], f"On {LOC['road']}, Mitzi agrees.",
            "Medium shot. Mitzi stands up on the wall, fluffs her fur, straightens her pink bow and lifts her nose "
            "proudly. [{c1}] She purrs: {q}", ROAD, lead=1.0, retention=alone("mitzi", extra=NOBODY)),
    15: part(["rocco"], f"At {LOC['gate']}, Rocco crows.",
             "Medium shot. Rocco the rooster stands on top of the wooden farmyard gate, flaps his red and gold wings "
             "and crows with all his might.", "a loud cock-a-doodle-doo, flapping wings",
             retention=alone("rocco", extra=NOBODY)),
    16: say(16, ["rocco"], f"At {LOC['gate']}, nobody listens.",
            "Medium close-up. Rocco hops down onto the gatepost, his comb drooping, and shrugs his wings. [{c1}] He "
            "crows sadly: {q}", ROAD, lead=0.8, retention=alone("rocco", extra=NOBODY)),
    17: say(17, ["rufus", "rocco"], f"At {LOC['gate']}, Rufus invites Rocco.",
            "Medium side two-shot. Rufus on the left wags his tail and grins up at Rocco on the gatepost on the "
            "right. [{c1}] Rufus says: {q}", ROAD, lead=1.0, retention=keep("rufus", "rocco", extra=NOBODY)),
    18: say(18, ["rocco"], f"At {LOC['gate']}, Rocco jumps down.",
            "Medium shot. Rocco flaps his wings and flutters down from the gate in a flurry of feathers, grinning. "
            "[{c1}] He crows: {q}", ROAD, lead=0.8, retention=alone("rocco", extra=NOBODY)),
    19: part(["dusty", "rufus", "mitzi", "rocco"], f"On {LOC['road']}, four friends walk together.",
             f"Wide side view. {FOUR}, walk together in a line from left to right along the dusty road in the "
             "afternoon sun.", "hooves, paws, happy chatter",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    20: part(["dusty", "rufus", "mitzi", "rocco"], f"On {LOC['road']}, they practise singing.",
             f"Medium wide side view. {FOUR}, walk along singing with their heads thrown back, all making music "
             "together.", "hee-haw, woof, meow, cock-a-doodle-doo",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    # ---------------- act 3: the house in the forest ----------------
    21: part([], f"Night in {LOC['forest']}.",
             "Wide shot of the deep dark forest at night: tall trees, a big round moon peeking through the branches, "
             "mist on the ground.", "an owl, wind in the trees, crickets", retention=EMPTY + NOBODY),
    22: say(22, ["mitzi"], f"In {LOC['forest']}, Mitzi is tired.",
            "Medium close-up in the moonlight. Mitzi shivers and lifts one sore paw, her ears flat. [{c1}] She "
            "sighs: {q}", FOREST, lead=1.0, retention=alone("mitzi", extra=NOBODY)),
    23: part(["rocco"], f"In {LOC['forest']}, Rocco flies up a tree.",
             "Medium low-angle shot. Rocco flaps up from branch to branch to the very top of a tall pine tree in the "
             "moonlight.", "flapping wings, rustling branches", retention=alone("rocco", extra=NOBODY)),
    24: say(24, ["rocco"], f"In {LOC['forest']}, Rocco sees a light.",
            "Medium close-up at the treetop. Rocco points one wing into the distance, his eyes wide. [{c1}] He calls "
            "down: {q}", FOREST, lead=1.0, retention=alone("rocco", extra=NOBODY)),
    25: part(["dusty"], f"At {LOC['house']}, Dusty peeks in.",
             "Medium side view. Dusty tiptoes up to the lit window of the little forest house and peeks over the "
             "windowsill, golden light on his grey face.", "creeping hooves, muffled laughter inside",
             retention=alone("dusty", extra=NOBODY)),
    26: part(["smallrobber", "chief", "bigrobber"], f"In {LOC['inside']}, three greedy robbers.",
             f"Medium wide side view. {ROBBERS}, sit around the long table piled with food and gold coins, laughing "
             "and counting coins.", "clinking coins, greedy laughter, a crackling fire",
             retention=keep("smallrobber", "chief", "bigrobber", extra=NOBODY)),
    27: say(27, ["chief"], f"In {LOC['inside']}, the robber chief boasts.",
            "Medium close-up. The robber chief twirls his long black moustache and lets gold coins trickle through "
            "his fingers. [{c1}] He laughs: {q}", HOUSE, lead=1.0, retention=alone("chief", extra=NOBODY)),
    28: say(28, ["dusty"], f"At {LOC['house']}, Dusty whispers.",
            "Medium close-up at the window. Dusty ducks down below the windowsill and whispers, his eyes wide. "
            "[{c1}] He whispers: {q}", FOREST, lead=1.0, retention=alone("dusty", extra=NOBODY)),
    29: say(29, ["rufus", "dusty"], f"At {LOC['house']}, Rufus wants a plan.",
            "Medium side two-shot under the window. Rufus on the left scratches his ear, thinking; Dusty on the "
            "right nods. [{c1}] Rufus whispers: {q}", FOREST, lead=1.0,
            retention=keep("rufus", "dusty", extra=NOBODY)),
    30: say(30, ["mitzi"], f"At {LOC['house']}, Mitzi's idea.",
            "Medium close-up. Mitzi's green eyes sparkle and she grins a sly, clever grin. [{c1}] She whispers: {q}",
            FOREST, lead=1.0, retention=alone("mitzi", extra=NOBODY)),
    # ---------------- act 4: the concert ----------------
    31: part(["dusty", "rufus"], f"At {LOC['house']}, Rufus climbs onto Dusty.",
             "Side view under the lit window. Dusty stands still at the bottom, and Rufus the hound climbs up and "
             "stands on Dusty's back, wobbling.", "scrabbling paws, a grunt",
             retention=keep("dusty", "rufus", extra=NOBODY)),
    32: part(["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['house']}, the animal tower.",
             f"{TOWER}. Mitzi climbs up last but one and Rocco flutters onto her head; the tower wobbles.",
             "scrabbling claws, flapping wings, a wobble",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    33: say(33, ["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['house']}, ready to sing.",
            f"{TOWER}. They all take a big breath together. [{{c1}}] Dusty whispers: {{q}}", FOREST, lead=1.0,
            retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    34: part(["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['house']}, the concert.",
             f"{TOWER}. All four sing at the top of their voices with their mouths wide open.",
             "hee-haw, woof woof, meow, cock-a-doodle-doo, all at once",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    35: part(["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['house']}, crash through the window.",
             "Medium side view. The tower of animals tips forward and tumbles in through the open window in a heap, "
             "the curtains flying.", "a tremendous crash, a jumble of animal noises",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    36: say(36, ["smallrobber", "chief", "bigrobber"], f"In {LOC['inside']}, the robbers panic.",
            f"Medium wide side view. {ROBBERS}, jump up from the table, their hats flying off and their hair standing "
            "on end. [{c1}] The chief screams: {q}", HOUSE, lead=0.8,
            retention=keep("smallrobber", "chief", "bigrobber", extra=NOBODY)),
    37: part(["smallrobber", "chief", "bigrobber"], f"At {LOC['house']}, the robbers run away.",
             "Wide side view outside. The three robbers burst out of the door and run from left to right into the "
             "dark forest, arms flailing, tripping over each other.", "running feet, yells, fading away",
             retention=keep("smallrobber", "chief", "bigrobber", extra=NOBODY)),
    38: part(["dusty", "rufus", "mitzi", "rocco"], f"In {LOC['inside']}, a wonderful supper.",
             f"Medium wide side view at the long table. {FOUR}, eat a wonderful supper of bread, pies and fruit, "
             "smiling, the fire crackling.", "happy munching, a crackling fire",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
    39: part(["mitzi"], f"In {LOC['inside']}, Mitzi sleeps by the fire.",
             "Medium shot. Mitzi curls up asleep on the warm hearth by the glowing embers, purring, her pink bow "
             "rising and falling.", "soft purring, crackling embers", retention=alone("mitzi", extra=NOBODY)),
    40: part(["chief"], f"At {LOC['house']}, the robber chief creeps back.",
             "Medium side view in the moonlight. The robber chief tiptoes from left to right towards the dark house, "
             "holding his floppy hat, looking left and right.", "tiptoeing, an owl, a creaky door",
             retention=alone("chief", extra=NOBODY)),
    # ---------------- act 5: the festival ----------------
    41: part([], f"In the dark {LOC['inside']}, two glowing eyes.",
             "Close shot in the dark room: by the fireplace, two big green eyes open and glow in the darkness.",
             "a soft growl, a creak", retention=EMPTY + " Only two glowing eyes in the dark." + NOBODY),
    42: part(["chief"], f"In {LOC['inside']}, the robber is startled.",
             "Medium shot in the dark room. The robber chief jumps in fright, his hat flying up, as hissing, barking, "
             "braying and crowing burst out all around him in the darkness.",
             "a hiss, woof, hee-haw, cock-a-doodle-doo", retention=alone("chief", extra=NOBODY)),
    43: say(43, ["chief"], f"In {LOC['forest']}, the robber runs for good.",
            "Medium side view. The robber chief runs from left to right into the dark forest as fast as he can, "
            "holding his hat on, his moustache flapping. [{c1}] He screams: {q}", FOREST, lead=0.8,
            retention=alone("chief", extra=NOBODY)),
    44: part(["rufus"], f"Morning in {LOC['inside']}, the bag of gold.",
             "Medium shot in the morning sunlight. Rufus sniffs under the table and pulls out a big brown sack "
             "bulging with gold coins, wagging his tail.", "sniffing, clinking coins, birds",
             retention=alone("rufus", extra=NOBODY)),
    45: say(45, ["dusty"], f"In {LOC['inside']}, Dusty does the right thing.",
            "Medium close-up. Dusty looks at the sack of gold, then nods firmly with a kind smile. [{c1}] He says: "
            "{q}", HOUSE, lead=1.0, retention=alone("dusty", extra=NOBODY)),
    46: part(["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['square']}, on the festival stage.",
             f"Medium wide side view on the wooden stage. {FOUR}, stand in a row under the colourful bunting and "
             "lanterns and bow to the audience in front of them.",
             "a cheering crowd off screen, festival music",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=" The audience is off screen." + NOBODY)),
    47: part(["dusty", "rufus", "mitzi", "rocco"], f"At {LOC['square']}, the big concert.",
             f"Medium wide side view on the stage. {FOUR}, sing and play together: Rufus beats a little drum, "
             "Mitzi sings, Rocco crows and Dusty brays, confetti falling.",
             "hee-haw, woof, meow, cock-a-doodle-doo, clapping and cheering",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=" The audience is off screen." + NOBODY)),
    48: say(48, ["rocco"], f"At {LOC['square']}, Rocco is thrilled.",
            "Medium close-up on the stage. Rocco puffs out his shiny chest, confetti in his feathers, and flaps his "
            "wings with joy. [{c1}] He crows: {q}", TOWN, lead=0.8, retention=alone("rocco", extra=NOBODY)),
    49: say(49, ["mitzi"], f"At {LOC['square']}, Mitzi's proud moment.",
            "Medium close-up on the stage. Mitzi takes a graceful bow, her pink bow bouncing, and smiles proudly. "
            "[{c1}] She says: {q}", TOWN, lead=1.0, retention=alone("mitzi", extra=NOBODY)),
    50: part(["dusty", "rufus", "mitzi", "rocco"], f"Ending: {LOC['house']} at sunset.",
             f"Wide side view at sunset outside the little forest house. {FOUR}, sit together on the porch making "
             "soft music, smoke curling from the crooked chimney.", "soft humming, birds, crickets",
             retention=keep("dusty", "rufus", "mitzi", "rocco", extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {ROAD: "road_bed", FOREST: "forest_bed", HOUSE: "house_bed", TOWN: "town_bed"})
SPOT = {}
SFX = {
    "road_bed": (24.0, "field recording of a quiet country road on a sunny day, birdsong, a breeze in poplar trees, "
                       "calm continuous ambience"),
    "forest_bed": (24.0, "field recording of a forest at night, crickets, a distant owl, soft wind, calm continuous "
                         "ambience"),
    "house_bed": (24.0, "field recording of a small wooden room with a crackling fireplace, calm continuous ambience"),
    "town_bed": (24.0, "field recording of a happy town festival square, distant crowd murmur and laughter, calm "
                       "continuous ambience"),
}
MUSIC = {
    "road": (92, "cheerful travelling children's music, accordion, clarinet and plucked strings, an old donkey sets "
                 "off to be a musician, German folk storybook, instrumental, medium tempo"),
    "friends": (88, "bouncy band children's music, tuba, clarinet, snare and accordion, four animal friends "
                    "marching, storybook comedy, instrumental, medium tempo"),
    "forest": (88, "mysterious night children's music, soft woodwinds, pizzicato strings and celesta, a dark forest "
                   "and robbers, storybook, instrumental, slow tempo"),
    "concert": (80, "big comic children's music, brass, timpani and xylophone, a crazy animal concert scares "
                    "robbers away, storybook comedy, instrumental, fast tempo"),
    "night": (40, "sneaky creepy-funny children's music, bassoon, pizzicato and woodblock, a robber tiptoes in the "
                  "dark, storybook comedy, instrumental, medium tempo"),
    "festival": (68, "joyful festival children's music, oompah brass band, accordion and tambourine, a town "
                     "celebration, storybook, instrumental, fast tempo"),
}
MUSIC_AT = {"road": 1, "friends": 11, "forest": 21, "concert": 31, "night": 40, "festival": 44}

POST = {
    "title": "The Bremen Town Musicians 🫏🐶🐱🐓 | Full Bedtime Story for Kids | Friends Together",
    "hook": ("An old donkey, a tired dog, a sad cat and a rooster nobody listens to… 🫏🐶🐱🐓 Together they set off "
             "to be musicians in the town of Bremen! But in a dark forest they find a house full of greedy robbers, "
             "and they have a very noisy idea. 🎶\n"
             "A long 3D animated Grimm fairy tale with read-along English subtitles: a funny animal tower, robbers "
             "who run away scared, and a big festival concert at the end."),
    "lesson": "everyone has something special to give, no matter how old, and friends are stronger together.",
    "ages": "3–8",
    "based_on": ('Based on the Brothers Grimm fairy tale "The Bremen Town Musicians" (public domain), retold with '
                 "original characters."),
    "chapters": {1: "Dusty the donkey", 7: "Rufus the dog", 11: "Mitzi and Rocco", 21: "The forest house",
                 31: "The concert", 40: "Glowing eyes", 44: "The Bremen festival"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องนักดนตรีแห่งเมืองเบรเมน ข้อคิด: ทุกคนมีของดีในตัว ไม่ว่าจะอายุเท่าไร และเพื่อนรวมกันเราแข็งแรงกว่า"),
    "hashtags": ["bremenmusicians", "bedtimestory", "kidsstory", "grimmfairytales", "friendship", "readalong"],
    "tags": ["the bremen town musicians", "town musicians of bremen", "grimm fairy tales for kids", "animal story for "
             "kids", "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "นักดนตรีแห่งเมืองเบรเมน"],
    "thumb": "the animal tower singing at the lit window (scene 34), big text \"HEE-HAW!\"",
    "video": "the_bremen_town_musicians_tela.mp4",
}
