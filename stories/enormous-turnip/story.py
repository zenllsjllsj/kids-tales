"""Kids Tales — The Enormous Turnip, LONG version (~6:48, 50 parts). Russian folk tale (Afanasyev / Tolstoy, public
domain), original characters. For ages 2–6: a repeating pulling chain, Grandpa, Grandma, Lily, Buster the dog,
Whiskers the cat and tiny Pip the mouse, until the turnip pops out and everyone shares the soup. The pulling chain is
always a side view with the turnip on the RIGHT and the line growing to the left. Storyboard: storyboard.md."""
from storykit import Kit, EMPTY, NOBODY, beds, narr_at

SHORT = "et"
TITLE = "The Enormous Turnip"
SUBTITLE = "a Russian folk tale"
MORAL = "Remember: when we work together, even the biggest job gets done, and even the smallest helper counts!"
OUT_NAME = "the_enormous_turnip"
NOTE = ("Russian folk tale, original characters. A repeating pulling chain for little ones; the tiny mouse makes the "
        "difference, and everyone shares the soup.")
RISK = ["Pulling chain (12–13, 17–18, 24–25, 29–30, 38–42): side view, turnip on the right, the line grows to the "
        "left; exact count up to six; Pip is tiny at the far left.",
        "The turnip pops out (42): action shot, everyone tumbles backwards; may need a re-roll.",
        "Everyone at the table (48, 50): six characters at one table; exact count."]

VOICES = {
    "GRANDPA": ("en-GB-RyanNeural", "-14%", "+0Hz", "rubberband=pitch=0.86:formant=preserved"),    # kind old farmer
    "GRANDMA": ("en-US-JennyNeural", "-12%", "+0Hz", "rubberband=pitch=0.9:formant=shifted"),      # warm grandma
    "LILY": ("en-GB-MaisieNeural", "-4%", "+0Hz", "anull"),                                        # 7-year-old girl
    "BUSTER": ("en-US-EricNeural", "-2%", "+0Hz", "rubberband=pitch=1.1:formant=shifted"),         # eager dog
    "WHISKERS": ("en-US-EmmaNeural", "-16%", "+0Hz", "rubberband=pitch=0.95:formant=preserved"),   # lazy cat
    "PIP": ("en-US-AnaNeural", "+0%", "+0Hz", "rubberband=pitch=1.4:formant=shifted"),             # tiny mouse
}
COLOR = {"N": "&H0000D7FF", "GRANDPA": "&H00F0C080", "GRANDMA": "&H004040E0", "LILY": "&H0040D0FF",
         "BUSTER": "&H0060A0D0", "WHISKERS": "&H00C0C0C0", "PIP": "&H00C080F0"}

LINES = [
    # act 1: the turnip grows
    (1, "N", "Once upon a time, a kind old grandpa planted a tiny turnip seed in his garden."),
    (2, "GRANDPA", "Grow, little turnip! Grow sweet and strong!"),
    (3, "N", "He watered it every morning, and the sun shone on it every day."),
    (4, "N", "And the turnip grew, and grew, and grew."),
    (5, "N", "It grew bigger than a cabbage. It grew bigger than a pumpkin!"),
    (6, "GRANDMA", "Goodness me! Have you seen the size of that turnip?"),
    (7, "N", "Soon, it was the biggest turnip anyone had ever seen."),
    (8, "GRANDPA", "It's time to pull it up. We'll make the biggest pot of soup!"),
    (9, "N", "Grandpa took hold of the leafy top. He pulled, and he pulled."),
    (10, "N", "But the turnip would not come up."),
    # act 2: Grandma and Lily
    (11, "GRANDPA", "Grandma! Come and help me pull!"),
    (12, "N", "Grandma held on to Grandpa, and Grandpa held on to the turnip."),
    (13, "N", "They pulled, and they pulled. Heave-ho! Heave-ho!"),
    (14, "N", "But the turnip would not come up."),
    (15, "GRANDMA", "Lily! Come and help us pull!"),
    (16, "LILY", "I'm coming, Grandma! I'm very strong!"),
    (17, "N", "Lily pulled Grandma, Grandma pulled Grandpa, and Grandpa pulled the turnip."),
    (18, "N", "They pulled, and they pulled. Heave-ho! Heave-ho!"),
    (19, "N", "But still the turnip would not come up."),
    (20, "LILY", "Oh dear! This turnip is stuck like glue!"),
    # act 3: the dog and the cat
    (21, "N", "Lily called to the dog, who was chasing his own tail."),
    (22, "LILY", "Buster! Come and help us pull!"),
    (23, "BUSTER", "Woof! I'm coming! Woof, woof!"),
    (24, "N", "Buster pulled Lily, Lily pulled Grandma, and Grandma pulled Grandpa!"),
    (25, "N", "They pulled, and they pulled. But the turnip would not come up."),
    (26, "BUSTER", "Woof! Let's ask the cat!"),
    (27, "N", "Buster ran to wake up the cat, who was sleeping in the sunshine."),
    (28, "WHISKERS", "Meow. Must I? Oh, all right, I'll help."),
    (29, "N", "The cat pulled Buster, Buster pulled Lily, Lily pulled Grandma, and Grandma pulled Grandpa!"),
    (30, "N", "They pulled until their faces went red. But the turnip would not come up!"),
    # act 4: the tiny mouse
    (31, "N", "Everyone sat down on the grass, puffing and panting."),
    (32, "GRANDMA", "It's no use. That turnip is just too big."),
    (33, "N", "Then, from under the garden fence, came a tiny squeak."),
    (34, "PIP", "Excuse me! May I help too?"),
    (35, "WHISKERS", "You? Ha! You're the smallest of us all!"),
    (36, "PIP", "Small friends can help too, you know!"),
    (37, "GRANDPA", "Every helper counts. Come on, little one!"),
    (38, "N", "So the mouse held on to the cat's tail, and they all lined up again."),
    (39, "N", "Mouse to cat, cat to dog, dog to Lily, Lily to Grandma, Grandma to Grandpa!"),
    (40, "N", "One, two, three... PULL!"),
    # act 5: pop!
    (41, "N", "They pulled, and they pulled, and they pulled..."),
    (42, "N", "...and POP! Up came the enormous turnip!"),
    (43, "N", "Everyone tumbled backwards in a big heap, laughing."),
    (44, "LILY", "We did it! We did it together!"),
    (45, "GRANDPA", "And it was the little mouse who made the difference!"),
    (46, "PIP", "Hooray! I helped! I really helped!"),
    (47, "N", "That evening, Grandma made the biggest pot of turnip soup in the whole world."),
    (48, "N", "Everyone sat down together, and there was plenty for all, even a tiny bowl for Pip."),
    (49, "GRANDMA", "Thank you, all of you. We couldn't have done it alone."),
    (50, "N", "And whenever a job was too big, they always remembered: together, we are strong!"),
]

BOARDS = {
    "grandpa": ("Grandpa, a kind old cartoon farmer with a bushy grey beard, a flat brown cap, a blue embroidered "
                "shirt with a rope belt, patched brown trousers and boots, standing with a warm smile."),
    "grandma": ("Grandma, a round kind cartoon grandmother with a red flowery headscarf, rosy cheeks, a green dress "
                "and a white apron, standing with a cheerful smile."),
    "lily": ("Lily, a 7-year-old cartoon girl with two long yellow braids, freckles, a red dress with white polka "
             "dots and red shoes, standing with a big smile."),
    "buster": ("Buster, a friendly medium-sized white cartoon dog with big brown spots, floppy ears, a red collar "
               "and a wagging tail, standing on four legs, no clothes."),
    "whiskers": ("Whiskers, a fluffy grey cartoon cat with green eyes, long white whiskers and a white tip on her "
                 "tail, a sleepy look, standing on four legs, no clothes."),
    "pip": ("Pip, a tiny cartoon mouse with soft brown fur, big round pink ears, a pink nose, a long thin tail and a "
            "cheerful face, standing on two legs, no clothes."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "grandpa": "Grandpa, a kind old cartoon farmer with a bushy grey beard, a flat brown cap and a blue embroidered shirt",
    "grandma": "Grandma, a round cartoon grandmother with a red flowery headscarf, a green dress and a white apron",
    "lily": "Lily, a 7-year-old cartoon girl with two long yellow braids and a red polka-dot dress",
    "buster": "Buster, a white cartoon dog with big brown spots, floppy ears and a red collar, no clothes",
    "whiskers": "Whiskers, a fluffy grey cartoon cat with green eyes and a white tail tip, no clothes",
    "pip": "Pip, a tiny cartoon brown mouse with big round pink ears, no clothes",
}
SHORTD = {"grandpa": "Grandpa with the grey beard", "grandma": "Grandma in the red headscarf",
          "lily": "Lily with the yellow braids", "buster": "Buster the spotty dog", "whiskers": "Whiskers the grey cat",
          "pip": "Pip the tiny mouse"}
K = Kit(LINES, SHORTD)
part, say, keep, alone = K.part, K.say, K.keep, K.alone

TURNIP = ("an enormous round white-and-purple turnip, half buried in the brown soil, with a bushy crown of big green "
          "leaves as tall as Grandpa")
ORDER = ["grandpa", "grandma", "lily", "buster", "whiskers", "pip"]
GRIP = {"grandpa": "Grandpa grips the turnip's big green leaves", "grandma": "Grandma holds Grandpa around the waist",
        "lily": "Lily holds Grandma around the waist", "buster": "Buster holds the back of Lily's dress in his teeth",
        "whiskers": "Whiskers holds Buster's tail in her paws", "pip": "tiny Pip holds the tip of Whiskers' tail"}


def chain(k, action):
    """side view of the pulling chain with the first k helpers; the turnip is always on the right"""
    who = ORDER[:k]
    return (f"Wide side view in the vegetable garden. On the far right is {TURNIP}. From right to left in one line: " +
            ", ".join(GRIP[c] for c in who) + f". {action}")


def chain_keep(k):
    extra = " The turnip stays on the right, in the ground." + NOBODY
    return alone(ORDER[0], extra=extra) if k == 1 else keep(*ORDER[:k], extra=extra)


LOC = {
    "garden": ("a sunny vegetable garden behind a little wooden farmhouse, neat rows of cabbages and carrots, a "
               "white picket fence and an apple tree"),
    "kitchen": ("a warm farmhouse kitchen with a big wooden table, a tiled stove and a huge copper soup pot, "
                "evening lamplight"),
}
GARDEN, KITCHEN = "garden ambience", "kitchen ambience"

PARTS = {
    # ---------------- act 1: the turnip grows ----------------
    1: part(["grandpa"], f"Opening: {LOC['garden']}, Grandpa plants a seed.",
            "Medium shot in the morning sun. Grandpa kneels in the brown soil, holds one tiny seed on his open palm "
            "towards the camera, then presses it gently into the ground.", "birds, a cockerel, soft digging",
            retention=alone("grandpa", extra=NOBODY)),
    2: say(2, ["grandpa"], f"In {LOC['garden']}, Grandpa talks to the seed.",
           "Medium close-up. Grandpa pats the little mound of soil and smiles kindly under his bushy grey beard. "
           "[{c1}] He says: {q}", GARDEN, lead=1.0, retention=alone("grandpa", extra=NOBODY)),
    3: part(["grandpa"], f"In {LOC['garden']}, Grandpa waters the seed.",
            "Medium side view. Grandpa waters the little mound of soil with a green watering can, sparkling water "
            "drops in the sunshine.", "watering, birdsong", retention=alone("grandpa", extra=NOBODY)),
    4: part([], f"In {LOC['garden']}, the turnip grows.",
            "Close shot of the soil. A small green shoot pops up, then big green leaves unfold and grow taller and "
            "taller in the sunshine, and the round white-and-purple top of a turnip starts to show.",
            "a magical growing shimmer, birds", retention=EMPTY + " Only the plant grows." + NOBODY),
    5: part([], f"In {LOC['garden']}, bigger than a pumpkin.",
            "Medium wide shot. Next to an orange pumpkin and a green cabbage, the turnip keeps swelling until it is "
            "far bigger than both of them, its leaves towering.", "a funny stretching creak, birds",
            retention=EMPTY + " Only the vegetables are in the shot." + NOBODY),
    6: say(6, ["grandma"], f"In {LOC['garden']}, Grandma is amazed.",
           "Medium shot. Grandma comes out of the farmhouse door with a basket, stops and drops it, her hands on her "
           "rosy cheeks. [{c1}] She gasps: {q}", GARDEN, lead=1.0, retention=alone("grandma", extra=NOBODY)),
    7: part([], f"In {LOC['garden']}, the biggest turnip ever.",
            f"Wide shot. In the middle of the vegetable garden stands {TURNIP}, its leaves rustling in the breeze, "
            "the little farmhouse behind it.", "wind in the leaves, birds", retention=EMPTY + NOBODY),
    8: say(8, ["grandpa"], f"In {LOC['garden']}, Grandpa decides to pull it up.",
           "Medium shot next to the enormous turnip. Grandpa rolls up his sleeves and spits on his hands, grinning. "
           "[{c1}] He says: {q}", GARDEN, lead=1.0, retention=alone("grandpa", extra=NOBODY)),
    9: part(["grandpa"], f"In {LOC['garden']}, Grandpa pulls.",
            chain(1, "He leans back and pulls with all his might, his cheeks puffed out and his cap slipping."),
            "straining grunts, creaking leaves", retention=chain_keep(1)),
    10: part(["grandpa"], f"In {LOC['garden']}, the turnip won't move.",
             "Medium close-up. Grandpa lets go, scratches his head under his cap and stares at the turnip, puzzled.",
             "a puzzled hmm, birds", retention=alone("grandpa", extra=NOBODY)),
    # ---------------- act 2: Grandma and Lily ----------------
    11: say(11, ["grandpa"], f"In {LOC['garden']}, Grandpa calls Grandma.",
            "Medium shot. Grandpa cups his hands around his mouth and calls towards the farmhouse. [{c1}] He calls: "
            "{q}", GARDEN, lead=1.0, retention=alone("grandpa", extra=NOBODY)),
    12: part(["grandpa", "grandma"], f"In {LOC['garden']}, Grandma joins in.",
             chain(2, "They both lean back, ready to pull."), "shuffling feet, a deep breath",
             retention=chain_keep(2)),
    13: part(["grandpa", "grandma"], f"In {LOC['garden']}, heave-ho.",
             chain(2, "They pull and pull, leaning back further and further, faces scrunched up."),
             "heave-ho grunts, creaking leaves", retention=chain_keep(2)),
    14: part(["grandpa", "grandma"], f"In {LOC['garden']}, still stuck.",
             "Medium side two-shot. Grandpa on the left and Grandma on the right let go and flop down, puffing, "
             "fanning their faces.", "puffing, a sigh", retention=keep("grandpa", "grandma", extra=NOBODY)),
    15: say(15, ["grandma"], f"In {LOC['garden']}, Grandma calls Lily.",
            "Medium shot. Grandma waves her apron towards the apple tree. [{c1}] She calls: {q}", GARDEN, lead=1.0,
            retention=alone("grandma", extra=NOBODY)),
    16: say(16, ["lily"], f"In {LOC['garden']}, Lily runs to help.",
            "Medium side view. Lily runs from left to right across the garden, her yellow braids bouncing, and "
            "flexes one arm like a strongman. [{c1}] She shouts: {q}", GARDEN, lead=1.0,
            retention=alone("lily", extra=NOBODY)),
    17: part(["grandpa", "grandma", "lily"], f"In {LOC['garden']}, three in the chain.",
             chain(3, "They all lean back, ready to pull."), "shuffling feet, a deep breath",
             retention=chain_keep(3)),
    18: part(["grandpa", "grandma", "lily"], f"In {LOC['garden']}, heave-ho again.",
             chain(3, "They pull and pull, leaning back, Lily's braids flying, everyone's cheeks red."),
             "heave-ho grunts, creaking leaves", retention=chain_keep(3)),
    19: part([], f"In {LOC['garden']}, the turnip doesn't budge.",
             f"Close shot of {TURNIP}: the soil around it does not crack at all, and one leaf just wiggles a little.",
             "a tiny wiggle, a funny boing", retention=EMPTY + NOBODY),
    20: say(20, ["lily"], f"In {LOC['garden']}, Lily is puzzled.",
            "Medium close-up. Lily sits on the grass with her arms crossed and frowns at the turnip. [{c1}] She "
            "sighs: {q}", GARDEN, lead=1.0, retention=alone("lily", extra=NOBODY)),
    # ---------------- act 3: the dog and the cat ----------------
    21: part(["buster"], f"In {LOC['garden']}, Buster chases his tail.",
             "Medium shot. Buster the spotty dog spins round and round in circles on the grass, chasing his own "
             "wagging tail.", "happy yips, spinning paws", retention=alone("buster", extra=NOBODY)),
    22: say(22, ["lily"], f"In {LOC['garden']}, Lily calls Buster.",
            "Medium shot. Lily pats her knees and whistles. [{c1}] She calls: {q}", GARDEN, lead=1.0,
            retention=alone("lily", extra=NOBODY)),
    23: say(23, ["buster"], f"In {LOC['garden']}, Buster comes running.",
            "Medium side view. Buster bounds from left to right across the garden, ears flapping, tongue out. "
            "[{c1}] He barks: {q}", GARDEN, lead=1.0, retention=alone("buster", extra=NOBODY)),
    24: part(["grandpa", "grandma", "lily", "buster"], f"In {LOC['garden']}, four in the chain.",
             chain(4, "They all lean back and pull together."), "heave-ho grunts, a growl, creaking leaves",
             retention=chain_keep(4)),
    25: part(["grandpa", "grandma", "lily", "buster"], f"In {LOC['garden']}, still stuck.",
             chain(4, "They pull and pull, then all wobble and stop, puffing."), "puffing, a disappointed whine",
             retention=chain_keep(4)),
    26: say(26, ["buster"], f"In {LOC['garden']}, Buster has an idea.",
            "Medium close-up. Buster sits up, wags his tail fast and tilts his head towards the farmhouse step. "
            "[{c1}] He barks: {q}", GARDEN, lead=1.0, retention=alone("buster", extra=NOBODY)),
    27: part(["whiskers"], f"In {LOC['garden']}, Whiskers sleeps in the sun.",
             "Medium shot. Whiskers the grey cat lies curled up asleep on the sunny farmhouse step, her tail "
             "twitching, purring.", "soft purring, birds", retention=alone("whiskers", extra=NOBODY)),
    28: say(28, ["whiskers"], f"In {LOC['garden']}, Whiskers wakes up.",
            "Medium close-up. Whiskers opens one green eye, yawns a huge yawn and stretches slowly. [{c1}] She "
            "yawns: {q}", GARDEN, lead=1.0, retention=alone("whiskers", extra=NOBODY)),
    29: part(["grandpa", "grandma", "lily", "buster", "whiskers"], f"In {LOC['garden']}, five in the chain.",
             chain(5, "They all lean back and pull together."), "heave-ho grunts, a meow, creaking leaves",
             retention=chain_keep(5)),
    30: part(["grandpa", "grandma", "lily", "buster", "whiskers"], f"In {LOC['garden']}, red faces.",
             chain(5, "They pull so hard that their faces go red, but the turnip does not move."),
             "straining grunts, creaking leaves", retention=chain_keep(5)),
    # ---------------- act 4: the tiny mouse ----------------
    31: part(["grandpa", "grandma", "lily"], f"In {LOC['garden']}, everyone sits down.",
             "Medium wide side view. From left to right, Grandpa, Grandma and Lily sit on the grass in a row, "
             "puffing and panting, fanning themselves.", "puffing, panting",
             retention=keep("grandpa", "grandma", "lily", extra=NOBODY)),
    32: say(32, ["grandma"], f"In {LOC['garden']}, Grandma gives up.",
            "Medium close-up. Grandma shakes her head and wipes her forehead with her apron. [{c1}] She sighs: {q}",
            GARDEN, lead=1.0, retention=alone("grandma", extra=NOBODY)),
    33: part([], f"In {LOC['garden']}, a squeak by the fence.",
             "Low close shot at the bottom of the white picket fence: a little hole in the grass, and the tall "
             "grass blades by it twitch.", "a tiny squeak, rustling grass",
             retention=EMPTY + " Only the grass moves." + NOBODY),
    34: say(34, ["pip"], f"In {LOC['garden']}, Pip the mouse appears.",
            "Low close shot by the fence. Pip the tiny mouse pops out of the hole, stands up on two legs and raises "
            "one tiny paw. [{c1}] He squeaks: {q}", GARDEN, lead=1.0, retention=alone("pip", extra=NOBODY)),
    35: say(35, ["whiskers"], f"In {LOC['garden']}, Whiskers laughs.",
            "Medium close-up. Whiskers the cat looks down, raises an eyebrow and laughs, covering her mouth with "
            "one paw. [{c1}] She laughs: {q}", GARDEN, lead=1.0, retention=alone("whiskers", extra=NOBODY)),
    36: say(36, ["pip"], f"In {LOC['garden']}, Pip stands tall.",
            "Low close shot. Pip puts his tiny paws on his hips, puffs out his chest and lifts his chin bravely. "
            "[{c1}] He squeaks: {q}", GARDEN, lead=1.0, retention=alone("pip", extra=NOBODY)),
    37: say(37, ["grandpa", "pip"], f"In {LOC['garden']}, Grandpa welcomes Pip.",
            "Medium close-up. Grandpa kneels down and holds out his open palm towards the camera, and tiny Pip "
            "hops onto it. [{c1}] Grandpa smiles: {q}", GARDEN, lead=1.0,
            retention=keep("grandpa", "pip", extra=NOBODY)),
    38: part(["whiskers", "pip"], f"In {LOC['garden']}, Pip holds the cat's tail.",
             "Low close side view. Tiny Pip on the left grabs the white tip of Whiskers' tail with both paws; "
             "Whiskers on the right looks back at him over her shoulder.", "a tiny squeak, a meow",
             retention=keep("whiskers", "pip", extra=NOBODY)),
    39: part(ORDER, f"In {LOC['garden']}, six in the chain.",
             chain(6, "Everyone gets ready, leaning back."), "shuffling feet, a deep breath",
             retention=chain_keep(6)),
    40: part(ORDER, f"In {LOC['garden']}, one, two, three, pull.",
             chain(6, "They take a big breath together and start to pull."), "a drumroll, one, two, three",
             retention=chain_keep(6)),
    # ---------------- act 5: pop! ----------------
    41: part(ORDER, f"In {LOC['garden']}, they pull and pull.",
             chain(6, "They pull and pull with all their might, leaning back further and further; the soil around "
                      "the turnip starts to crack."), "heave-ho grunts, cracking soil",
             retention=chain_keep(6)),
    42: part([], f"In {LOC['garden']}, POP!",
             "Close shot of the turnip: the soil bursts open and the enormous white-and-purple turnip pops right out "
             "of the ground, flying up with its long roots dangling and a shower of soil.",
             "a huge POP, flying soil, whoosh",
             retention=EMPTY + " Only the turnip moves." + NOBODY),
    43: part(ORDER, f"In {LOC['garden']}, everyone tumbles.",
             "Wide side view. From right to left, Grandpa, Grandma, Lily, Buster, Whiskers and tiny Pip tumble "
             "backwards onto the grass in a big laughing heap, the enormous turnip lying on its side next to "
             "them.", "a tumble, thumps, laughter", retention=keep(*ORDER, extra=NOBODY)),
    44: say(44, ["lily"], f"In {LOC['garden']}, Lily cheers.",
            "Medium shot. Lily jumps up out of the heap with grass in her braids and throws both arms in the air. "
            "[{c1}] She cheers: {q}", GARDEN, lead=1.0, retention=alone("lily", extra=NOBODY)),
    45: say(45, ["grandpa"], f"In {LOC['garden']}, Grandpa praises Pip.",
            "Medium close-up. Grandpa sits on the grass laughing and points down at the ground beside him. [{c1}] "
            "He says: {q}", GARDEN, lead=1.0, retention=alone("grandpa", extra=NOBODY)),
    46: say(46, ["pip"], f"In {LOC['garden']}, Pip dances.",
            "Low close shot. Pip stands on top of the enormous turnip and does a happy little dance, waving his "
            "tiny paws. [{c1}] He squeaks: {q}", GARDEN, lead=1.0, retention=alone("pip", extra=NOBODY)),
    47: part(["grandma"], f"In {LOC['kitchen']}, the biggest pot of soup.",
             "Medium shot. Grandma stirs a huge copper pot of steaming turnip soup on the stove with a big wooden "
             "spoon, standing on a little stool, smiling.", "bubbling soup, a happy hum",
             retention=alone("grandma", extra=NOBODY)),
    48: part(ORDER, f"In {LOC['kitchen']}, soup for everyone.",
             "Wide shot of the big wooden table in the lamplight. Around it sit Grandpa, Grandma and Lily on chairs, "
             "Buster and Whiskers on stools, and tiny Pip on the table with a thimble-sized bowl, all eating soup "
             "and smiling.", "spoons clinking, happy slurps",
             retention=keep(*ORDER, extra=NOBODY)),
    49: say(49, ["grandma"], f"In {LOC['kitchen']}, Grandma says thank you.",
            "Medium close-up. Grandma raises her soup spoon and smiles warmly round the table. [{c1}] She says: {q}",
            KITCHEN, lead=1.0, retention=alone("grandma", extra=NOBODY)),
    50: part(ORDER, f"Ending: {LOC['kitchen']}, everyone together.",
             "Wide shot of the warm kitchen at night. Grandpa, Grandma and Lily sit at the table with full tummies, "
             "Buster and Whiskers curled up beside them, tiny Pip asleep in an empty bowl, the lamp glowing.",
             "a ticking clock, soft snores, crickets", retention=keep(*ORDER, extra=NOBODY)),
}

NARR_AT = narr_at(LINES)
BEDS = beds(PARTS, {GARDEN: "garden_bed", KITCHEN: "kitchen_bed"})
SPOT = {}
SFX = {
    "garden_bed": (24.0, "field recording of a sunny countryside vegetable garden, birdsong, a distant cockerel, "
                         "calm continuous ambience"),
    "kitchen_bed": (24.0, "field recording of a warm farmhouse kitchen in the evening, a bubbling pot, a ticking "
                          "clock, calm continuous ambience"),
}
MUSIC = {
    "grow": (92, "gentle magical children's music, balalaika, flute and glockenspiel, a seed growing in a garden, "
                 "Russian folk storybook, instrumental, medium tempo"),
    "pull": (88, "comic heave-ho children's music, accordion, tuba and pizzicato strings, pulling a giant turnip, "
                 "Russian folk storybook comedy, instrumental, medium tempo"),
    "animals": (88, "bouncy playful children's music, balalaika, clarinet and xylophone, a dog and a cat join in, "
                    "Russian folk storybook comedy, instrumental, medium tempo"),
    "mouse": (88, "building hopeful children's music, strings, flute and drumroll, a tiny mouse helps, storybook, "
                  "instrumental, growing tempo"),
    "pop": (56, "joyful celebration children's music, accordion, brass and tambourine, the turnip pops out, Russian "
                "folk storybook, instrumental, fast tempo"),
    "soup": (45, "warm cosy ending children's music, balalaika, soft strings and glockenspiel, soup together at "
                 "night, storybook, instrumental, slow tempo"),
}
MUSIC_AT = {"grow": 1, "pull": 11, "animals": 21, "mouse": 31, "pop": 41, "soup": 47}

POST = {
    "title": "The Enormous Turnip 🥕👵🐶🐱🐭 | Full Bedtime Story for Kids | Teamwork",
    "hook": ("Grandpa's turnip grows bigger than a cabbage… bigger than a pumpkin… ENORMOUS! 🌱 He pulls and pulls, "
             "but it won't come up. Grandma helps, then Lily, then Buster the dog and Whiskers the cat… heave-ho! 💪 "
             "Who can help them now? A tiny mouse! 🐭\n"
             "A long 3D animated Russian folk tale with read-along English subtitles: a fun repeating story for "
             "little ones about teamwork, and a big pot of soup for everyone."),
    "lesson": "when we work together, even the biggest job gets done, and even the smallest helper counts.",
    "ages": "2–6",
    "based_on": ('Based on the Russian folk tale "The Enormous Turnip" (public domain), retold with original '
                 "characters."),
    "chapters": {1: "A tiny seed", 9: "Grandpa pulls", 11: "Grandma and Lily", 21: "The dog and the cat",
                 31: "The tiny mouse", 41: "POP!", 47: "Turnip soup"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องหัวผักกาดยักษ์ ข้อคิด: ช่วยกันทำงานจะสำเร็จ และผู้ช่วยตัวเล็กที่สุดก็มีความหมาย"),
    "hashtags": ["theenormousturnip", "bedtimestory", "kidsstory", "folktale", "teamwork", "readalong"],
    "tags": ["the enormous turnip", "giant turnip story", "teamwork story for kids", "folk tales for kids",
             "bedtime stories for kids", "stories with moral", "read along story", "english stories for kids",
             "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "หัวผักกาดยักษ์"],
    "thumb": "the whole pulling chain with the turnip popping out in a shower of soil (scenes 41 + 42), big text "
             "\"HEAVE-HO!\"",
    "video": "the_enormous_turnip_tela.mp4",
}
