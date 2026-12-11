"""Kids Tales — Goldilocks and the Three Bears, LONG version (~6:48, 50 parts). English fairy tale (public domain);
original characters. Storyboard: storyboard.md. Goldie gets lost, goes in without asking; kind ending: she says
sorry, helps Papa fix the chair, Mama makes new porridge and they share it, and the bears walk her home.
The 2-minute version is kept as story_2min.py.bak (+ storyboard_2min.md, audio/lines_2min).
tela lessons built in: empty shots get a "no characters" retention; groups get exact counts; no signs or labels;
props and colours named in the shot; Goldie shares a shot with at most one bear except the probed group parts."""

SHORT = "gl"
TITLE = "Goldilocks and the Three Bears"
SUBTITLE = "an English fairy tale"
MORAL = "Remember: always ask before you take!"
OUT_NAME = "goldilocks_and_the_three_bears"

VOICES = {
    "GOLDIE": ("en-US-AnaNeural", "-8%", "+0Hz", "anull"),                                       # curious girl
    "PAPA": ("en-GB-RyanNeural", "-20%", "+0Hz", "rubberband=pitch=0.84:formant=preserved"),      # deep, slow
    "MAMA": ("en-US-JennyNeural", "-14%", "+0Hz", "anull"),                                      # warm
    "BABY": ("en-GB-MaisieNeural", "-8%", "+0Hz", "rubberband=pitch=1.1:formant=shifted"),        # little cub
}
COLOR = {"N": "&H0000D7FF", "GOLDIE": "&H005050FF", "PAPA": "&H0060A0D0", "MAMA": "&H00B469FF", "BABY": "&H00F0B070"}

LINES = [
    # act 1: the bears' morning
    (1, "N", "Deep in the woods, in a little cottage with a round door, lived three bears."),
    (2, "N", "There was big Papa Bear, middle-sized Mama Bear, and little Baby Bear."),
    (3, "MAMA", "Breakfast time! I made porridge with honey!"),
    (4, "BABY", "A big bowl, a middle bowl, and a little bowl for me!"),
    (5, "PAPA", "Ouch! This porridge is too hot!"),
    (6, "MAMA", "Let's go for a walk in the woods while it cools."),
    (7, "N", "So the three bears went for a walk, and they left the door open, just a little."),
    (8, "BABY", "Look, Papa! A butterfly!"),
    # act 2: Goldie gets lost
    (9, "N", "Not far away, a little girl called Goldilocks was picking flowers."),
    (10, "GOLDIE", "One more flower... and one more!"),
    (11, "N", "She skipped deeper and deeper into the woods, until she didn't know the way home."),
    (12, "GOLDIE", "Oh no... where am I?"),
    (13, "N", "Then she saw a little cottage with a round door."),
    (14, "GOLDIE", "Hello? Is anybody home?"),
    (15, "N", "Nobody answered. The door creaked open..."),
    (16, "N", "Goldilocks should have waited outside. But she was very, very curious!"),
    (17, "GOLDIE", "Mmm! Something smells yummy!"),
    # act 3: just right
    (18, "N", "On the table were three bowls of porridge."),
    (19, "GOLDIE", "Ow! This one is too hot!"),
    (20, "GOLDIE", "Brrr! This one is too cold!"),
    (21, "GOLDIE", "Mmm! This one is just right!"),
    (22, "N", "And she ate it all up!"),
    (23, "N", "Next, she saw three chairs by the fire."),
    (24, "GOLDIE", "This chair is too hard!"),
    (25, "GOLDIE", "This chair is too soft!"),
    (26, "GOLDIE", "This chair is just right!"),
    (27, "N", "But she wiggled, and wobbled, and... CRACK!"),
    (28, "GOLDIE", "Oops!"),
    (29, "N", "Feeling sleepy, Goldilocks went upstairs and found three beds."),
    (30, "GOLDIE", "Too hard... too soft... this one is just right!"),
    (31, "N", "And she fell fast asleep."),
    # act 4: the bears come home
    (32, "N", "Soon, the three bears came home from their walk."),
    (33, "PAPA", "Someone's been eating my porridge!"),
    (34, "MAMA", "Someone's been eating my porridge too!"),
    (35, "BABY", "Someone ate MY porridge, and it's all gone!"),
    (36, "PAPA", "Someone's been sitting in my chair!"),
    (37, "BABY", "And someone broke my little chair!"),
    (38, "N", "The three bears tiptoed up the stairs."),
    (39, "PAPA", "Someone's been lying in my bed!"),
    (40, "BABY", "Someone's sleeping in MY bed! Here she is!"),
    (41, "GOLDIE", "Oh! Bears!"),
    # act 5: sorry, and new friends
    (42, "GOLDIE", "I'm so sorry! I got lost, and I was so hungry."),
    (43, "MAMA", "Next time, always ask before you take."),
    (44, "GOLDIE", "I will! And I'll help fix the chair!"),
    (45, "N", "So Goldilocks and Papa Bear fixed the little chair together."),
    (46, "BABY", "My chair is better than new!"),
    (47, "N", "Mama Bear made a new pot of porridge, and this time, they shared it."),
    (48, "GOLDIE", "Thank you! It's just right!"),
    (49, "PAPA", "Come on, little one. We'll walk you home."),
    (50, "N", "Goldilocks learned to always ask first, and she made three new friends!"),
]


def q(n, k=0):
    """the k-th spoken line of part n, in quotes, so the shot text always matches LINES"""
    return '"' + [t for p, w, t in LINES if p == n and w != "N"][k] + '"'


BOARDS = {
    "goldie": ("Goldie, a 6-year-old cartoon girl with bouncy golden curls, big blue eyes, freckles, a red dress, "
               "white socks and red shoes, holding a little basket of flowers, standing."),
    "papa": ("Papa Bear, a big friendly brown cartoon bear with round glasses and a red-and-black checked shirt, "
             "standing upright."),
    "mama": ("Mama Bear, a medium-sized brown cartoon bear with a flowery yellow apron and a kind smile, standing "
             "upright."),
    "baby": ("Baby Bear, a small fluffy light-brown cartoon bear cub with big round eyes and blue dungarees, "
             "standing upright."),
}
BOARD_SEEDS = [11, 23, 37]
DESC = {
    "goldie": ("Goldie, a 6-year-old cartoon girl with bouncy golden curls, big blue eyes, a red dress, white socks "
               "and red shoes"),
    "papa": "Papa Bear, the biggest bear, brown, with round black glasses and a red-and-black checked shirt",
    "mama": "Mama Bear, a middle-sized brown bear wearing a yellow flowery apron",
    "baby": "Baby Bear, the smallest bear, a fluffy light-brown bear cub in blue dungarees",
}
BEARS = ["papa", "mama", "baby"]
BEARS_KEEP = ("Keep the three bears the same for the whole clip: exactly three bears, each appearing once: big Papa "
              "Bear with glasses and a checked shirt, middle-sized Mama Bear in a yellow apron, and small Baby Bear "
              "in blue dungarees. Never a copy of any of them and never a fourth bear.")
EMPTY = ("There are no characters in this shot, only the place itself. Keep the place, light and colours the same "
         "for the whole clip.")
LOC = {
    "woods": "sunny storybook woods with tall trees, ferns and wildflowers",
    "cottage": "a little wooden cottage with a round green door and a red chimney in sunny woods",
    "kitchen": ("the cosy cottage kitchen: a wooden table, a stone fireplace, copper pots and warm morning sunlight "
                "through a little window"),
    "living": "the cosy cottage living room by the stone fireplace",
    "bedroom": "the cottage bedroom upstairs with three wooden beds and patchwork quilts",
    "deep": "deep shady woods with very tall old trees and twisting roots",
    "meadow": "a sunny meadow full of colourful wildflowers at the edge of the woods",
}

SHOT = "[Shot 1 | 0.0-8.0s] "


def part(who, summary, shot, sound, cues=None, lead=1.4, **kw):
    p = {"who": who, "summary": summary, "shot": SHOT + shot, "sound": sound, **kw}
    if cues:
        p.update(cues=cues, lead=lead)
    return p


PARTS = {
    # ---------------- act 1: the bears' morning ----------------
    1: part([], f"Opening: {LOC['cottage']}.",
            "Wide establishing shot, slow push-in through the sunny trees towards the little wooden cottage with the "
            "round green door and the red chimney, a thin curl of smoke rising.",
            "woodland birds, gentle breeze, a soft crackling fire far away", retention=EMPTY),
    2: part(BEARS, f"In {LOC['kitchen']}, the three bears sit at the table.",
            "Medium wide shot. The three bears sit side by side at the wooden table: big Papa Bear on the left, Mama "
            "Bear in the middle and little Baby Bear on the right. They smile and wave hello.",
            "cosy kitchen, crackling fire, birds outside", retention=BEARS_KEEP),
    3: part(["mama"], f"In {LOC['kitchen']}, Mama Bear stirs the porridge.",
            "Medium shot. Mama Bear stirs a big copper pot of porridge by the fireplace with a wooden spoon, then "
            "lifts the spoon happily. [{c1}] She says: " + q(3), "kitchen ambience", cues=["p03_1_mama.wav"],
            lead=1.6),
    4: part(["baby"], f"In {LOC['kitchen']}, Baby Bear points at the three bowls.",
            "Medium close-up. Baby Bear stands on his little chair at the table and points at three blue bowls of "
            "porridge one by one: a big bowl, a middle bowl and a little bowl. [{c1}] He says: " + q(4),
            "kitchen ambience", cues=["p04_1_baby.wav"], lead=1.0),
    5: part(["papa"], f"In {LOC['kitchen']}, Papa Bear burns his tongue.",
            "Medium close-up. Papa Bear blows on a big spoonful of steaming porridge, tastes it, then his eyes go "
            "wide and he fans his open mouth with his paw. [{c1}] He says: " + q(5),
            "kitchen ambience", cues=["p05_1_papa.wav"], lead=2.4),
    6: part(["mama"], f"In {LOC['kitchen']}, Mama Bear has an idea.",
            "Medium close-up. Mama Bear smiles, taps her chin, then points towards the round green door. [{c1}] She "
            "says: " + q(6), "kitchen ambience", cues=["p06_1_mama.wav"], lead=1.4),
    7: part(BEARS, f"Outside {LOC['cottage']}, the bears go for a walk.",
            "Wide side view of the sunny woodland path in front of the cottage. The three bears walk from left to "
            "right along the path, one behind the other, all the way across the frame: big Papa Bear in front, Mama "
            "Bear in her yellow apron next, and little Baby Bear skipping last. Behind them, the round green door "
            "stays open just a crack.", "woodland birds, footsteps on the path", retention=BEARS_KEEP),
    8: part(["baby"], f"In {LOC['woods']}, Baby Bear sees a butterfly.",
            "Medium shot. Baby Bear stops on the woodland path and points up at a bright blue butterfly fluttering "
            "around his head, laughing. [{c1}] He says: " + q(8), "woods ambience", cues=["p08_1_baby.wav"],
            lead=1.4),
    # ---------------- act 2: Goldie gets lost ----------------
    9: part(["goldie"], f"In {LOC['meadow']}, Goldie picks flowers.",
            "Wide shot. Goldie skips through the sunny meadow full of wildflowers, swinging her little basket and "
            "picking flowers.", "meadow birds, a gentle breeze, happy humming"),
    10: part(["goldie"], f"In {LOC['meadow']}, Goldie adds a flower to her basket.",
             "Medium close-up. Goldie picks a pink flower, sniffs it with a big smile and puts it in her little "
             "basket, then reaches for another one. [{c1}] She says: " + q(10),
             "meadow ambience", cues=["p10_1_goldie.wav"], lead=1.6),
    11: part(["goldie"], f"Goldie skips into {LOC['deep']}.",
             "Wide shot. Little Goldie skips along a narrow path deeper into the woods, the trees growing taller and "
             "darker around her, until she slows down and stops.",
             "rustling leaves, an owl hooting far away, soft footsteps"),
    12: part(["goldie"], f"In {LOC['deep']}, Goldie is lost.",
             "Medium close-up. Goldie turns around and around, holding her basket tight, looking worried at the tall "
             "trees. [{c1}] She says: " + q(12), "deep woods ambience", cues=["p12_1_goldie.wav"], lead=2.0),
    13: part(["goldie"], f"Goldie finds {LOC['cottage']}.",
             "Medium shot from behind Goldie's shoulder. She pushes aside big green ferns and, in a sunny clearing "
             "ahead, sees the little wooden cottage with the round green door. Her face lights up.",
             "birdsong returns, a gentle breeze"),
    14: part(["goldie"], f"At {LOC['cottage']}, Goldie knocks.",
             "Medium shot. Goldie stands at the round green door of the cottage and knocks on it three times, then "
             "leans in to listen. [{c1}] She calls: " + q(14), "woods ambience", cues=["p14_1_goldie.wav"],
             lead=2.0),
    15: part(["goldie"], f"At {LOC['cottage']}, the door creaks open.",
             "Close shot. The round green door slowly creaks open by itself, and Goldie's curious face peeks through "
             "the gap into the cosy cottage.", "a long creaky door, a curious hush"),
    16: part(["goldie"], f"Goldie tiptoes into {LOC['kitchen']}.",
             "Medium shot. Goldie tiptoes into the cottage on her toes, looking around with big curious eyes, "
             "holding her basket close.", "soft tiptoe footsteps, a crackling fire"),
    17: part(["goldie"], f"In {LOC['kitchen']}, Goldie smells something yummy.",
             "Medium close-up. Goldie closes her eyes, sniffs the air and smiles a big hungry smile, rubbing her "
             "tummy. [{c1}] She says: " + q(17), "kitchen ambience", cues=["p17_1_goldie.wav"], lead=1.8),
    # ---------------- act 3: just right ----------------
    18: part([], f"In {LOC['kitchen']}, three bowls of porridge on the table.",
             "Close shot of the wooden table: three blue bowls of porridge in a row, a big bowl, a middle bowl and a "
             "little bowl, each with a wooden spoon, steam curling gently up in the sunlight.",
             "a crackling fire, a quiet kitchen", retention=EMPTY),
    19: part(["goldie"], f"In {LOC['kitchen']}, the big bowl is too hot.",
             "Medium close-up at the table. Goldie tastes porridge from the big blue bowl, then jumps back and fans "
             "her mouth with her hand. [{c1}] She says: " + q(19), "kitchen ambience", cues=["p19_1_goldie.wav"],
             lead=1.8),
    20: part(["goldie"], f"In {LOC['kitchen']}, the middle bowl is too cold.",
             "Medium close-up at the table. Goldie tastes porridge from the middle blue bowl and shivers, hugging "
             "herself. [{c1}] She says: " + q(20), "kitchen ambience", cues=["p20_1_goldie.wav"], lead=1.8),
    21: part(["goldie"], f"In {LOC['kitchen']}, the little bowl is just right.",
             "Medium close-up at the table. Goldie tastes porridge from the little blue bowl and her face lights up "
             "with a big happy smile. [{c1}] She says: " + q(21), "kitchen ambience", cues=["p21_1_goldie.wav"],
             lead=1.8),
    22: part(["goldie"], f"In {LOC['kitchen']}, Goldie eats all the porridge.",
             "Medium close-up at the table. Goldie eats spoonful after spoonful very fast from the little blue bowl, "
             "then shows the empty bowl and licks her lips.", "spoon clinks, happy munching"),
    23: part(["goldie"], f"In {LOC['living']}, Goldie sees three chairs.",
             "Medium wide shot by the stone fireplace. Goldie walks towards three wooden chairs in a row: a very "
             "big chair, a middle-sized chair with puffy pink cushions and a little chair.",
             "a crackling fire, soft footsteps"),
    24: part(["goldie"], f"In {LOC['living']}, the big chair is too hard.",
             "Medium shot. Goldie climbs up onto the very big wooden chair, her legs dangling high above the floor, "
             "and wriggles uncomfortably. [{c1}] She says: " + q(24), "living ambience",
             cues=["p24_1_goldie.wav"], lead=2.0),
    25: part(["goldie"], f"In {LOC['living']}, the middle chair is too soft.",
             "Medium shot. Goldie sits on the middle-sized chair and sinks deep down into its puffy pink cushions "
             "until only her head and red shoes poke out. [{c1}] She says: " + q(25), "living ambience",
             cues=["p25_1_goldie.wav"], lead=2.4),
    26: part(["goldie"], f"In {LOC['living']}, the little chair is just right.",
             "Medium shot. Goldie sits on the little wooden chair, swings her legs and smiles happily. [{c1}] She "
             "says: " + q(26), "living ambience", cues=["p26_1_goldie.wav"], lead=1.6),
    27: part(["goldie"], f"In {LOC['living']}, the little chair breaks.",
             "Medium shot. Goldie wiggles and wobbles on the little wooden chair, rocking it from side to side, "
             "until its little legs snap and the chair breaks into pieces under her.",
             "creaking wood, a loud funny crack, a soft thump"),
    28: part(["goldie"], f"In {LOC['living']}, Goldie sits among the broken pieces.",
             "Medium close-up. Goldie sits on the floor among the broken pieces of the little chair and covers her "
             "mouth with both hands. [{c1}] She squeaks: " + q(28), "living ambience",
             cues=["p28_1_goldie.wav"], lead=2.0),
    29: part(["goldie"], f"Goldie goes upstairs to {LOC['bedroom']}.",
             "Medium wide side view inside the cosy cottage, by the fireplace. Goldie stands at the bottom of the "
             "wooden staircase, stretches her arms and yawns a big sleepy yawn, rubs her eyes, then slowly climbs "
             "the wooden stairs step by step, holding the handrail, and stays in view the whole time.",
             "creaky wooden stairs, a big yawn",
             retention=("Goldie is the only person in the whole house. There is no other child, girl or "
                        "person anywhere; never a second girl.")),
    30: part(["goldie"], f"In {LOC['bedroom']}, Goldie tries the beds.",
             "Medium wide shot. Goldie bounces on the big hard bed, then flops into the middle soft bed and sinks "
             "deep, then lies down on the little bed with a happy sigh. [{c1}] She says: " + q(30),
             "bedroom ambience", cues=["p30_1_goldie.wav"], lead=0.8),
    31: part(["goldie"], f"In {LOC['bedroom']}, Goldie falls asleep.",
             "Close shot. Goldie sleeps peacefully in the little bed under a patchwork quilt, her golden curls on the "
             "pillow, smiling in her sleep.", "soft snoring, a quiet ticking clock"),
    # ---------------- act 4: the bears come home ----------------
    32: part(BEARS, f"The bears walk back to {LOC['cottage']}.",
             "Wide shot. The three bears walk back up the sunny woodland path towards the cottage in a line: Papa "
             "Bear in front, Mama Bear, then little Baby Bear carrying a handful of berries.",
             "woodland birds, footsteps on the path", retention=BEARS_KEEP),
    33: part(["papa"], f"In {LOC['kitchen']}, Papa Bear looks at his bowl.",
             "Medium close-up. Papa Bear leans over his big blue bowl and frowns at the spoon sticking out of it, "
             "pushing his glasses up his nose. [{c1}] He rumbles: " + q(33), "kitchen ambience",
             cues=["p33_1_papa.wav"], lead=1.6),
    34: part(["mama"], f"In {LOC['kitchen']}, Mama Bear looks at her bowl.",
             "Medium close-up. Mama Bear looks into her middle blue bowl and puts a paw on her cheek in surprise. "
             "[{c1}] She says: " + q(34), "kitchen ambience", cues=["p34_1_mama.wav"], lead=1.4),
    35: part(["baby"], f"In {LOC['kitchen']}, Baby Bear's bowl is empty.",
             "Medium close-up. Baby Bear holds up his little blue bowl and turns it upside down: it is completely "
             "empty. His lip wobbles. [{c1}] He cries: " + q(35), "kitchen ambience", cues=["p35_1_baby.wav"],
             lead=1.6),
    36: part(["papa"], f"In {LOC['living']}, Papa Bear looks at his chair.",
             "Medium shot. Papa Bear stands by his very big wooden chair and points at the crumpled cushion on it. "
             "[{c1}] He says: " + q(36), "living ambience", cues=["p36_1_papa.wav"], lead=1.6),
    37: part(["baby"], f"In {LOC['living']}, Baby Bear finds his broken chair.",
             "Medium close-up. Baby Bear kneels by the broken pieces of his little wooden chair, holding up one "
             "little chair leg with sad eyes. [{c1}] He says: " + q(37), "living ambience",
             cues=["p37_1_baby.wav"], lead=1.6),
    38: part(BEARS, "The three bears tiptoe up the stairs.",
             "Medium wide shot of the wooden stairs. The three bears tiptoe up the stairs one behind the other: Papa "
             "Bear first, then Mama Bear, then little Baby Bear, all on their tiptoes.",
             "creaky stairs, a tense quiet", retention=BEARS_KEEP),
    39: part(["papa"], f"In {LOC['bedroom']}, Papa Bear looks at his bed.",
             "Medium shot. Papa Bear stands by his big bed and points at the rumpled quilt. [{c1}] He says: "
             + q(39), "bedroom ambience", cues=["p39_1_papa.wav"], lead=1.6),
    40: part(["baby", "goldie"], f"In {LOC['bedroom']}, Baby Bear finds Goldie in his bed.",
             "Medium shot. From the very first frame, Goldie is fast asleep in the little bed under the patchwork "
             "quilt, and Baby Bear, the only bear in the room, stands beside the bed and points at her with wide "
             "eyes. [{c1}] He says: " + q(40), "bedroom ambience", cues=["p40_1_baby.wav"], lead=1.4,
             retention=("Keep both the same for the whole clip: exactly one small bear cub, Baby Bear in blue "
                        "dungarees, and one sleeping girl, Goldie. Never a second bear cub.")),
    41: part(["goldie", "papa", "mama", "baby"], f"In {LOC['bedroom']}, Goldie wakes up.",
             "Medium wide side view of the little bed. From the first frame the three bears stand together at the "
             "foot of the bed looking at Goldie: Papa Bear, Mama Bear and little Baby Bear. Goldie wakes up, sits "
             "bolt upright in the little bed, sees the three bears and her eyes go wide. [{c1}] She gasps: " + q(41),
             "bedroom ambience", cues=["p41_1_goldie.wav"], lead=2.4,
             retention=("Keep everyone the same for the whole clip: exactly one girl, Goldie in her red dress, and "
                        "exactly three bears: Papa Bear with glasses and a checked shirt, Mama Bear in a yellow "
                        "apron and small Baby Bear in blue dungarees. There are no people other than Goldie. "
                        "Never a copy of anyone.")),
    # ---------------- act 5: sorry, and new friends ----------------
    42: part(["goldie", "mama"], f"In {LOC['bedroom']}, Goldie says sorry.",
             "Medium side two-shot. Goldie sits on the edge of the little bed on the left, holds her hands together "
             "and looks up with sorry eyes at Mama Bear, who stands on the right in her yellow apron and listens. "
             "[{c1}] Goldie says: " + q(42), "bedroom ambience", cues=["p42_1_goldie.wav"], lead=1.0,
             retention=("Keep both the same for the whole clip: exactly one girl, Goldie in her red dress, and "
                        "exactly one bear, Mama Bear in her yellow apron. Never a second girl and never a copy "
                        "of anyone.")),
    43: part(["mama"], f"In {LOC['bedroom']}, Mama Bear answers kindly.",
             "Medium close-up. Mama Bear kneels down with a warm smile and gently wags one paw like a kind teacher. "
             "[{c1}] She says: " + q(43), "bedroom ambience", cues=["p43_1_mama.wav"], lead=1.4),
    44: part(["goldie"], f"In {LOC['bedroom']}, Goldie wants to help.",
             "Medium close-up. Goldie nods hard, then hops off the bed with a big determined smile and rolls up her "
             "sleeves. [{c1}] She says: " + q(44), "bedroom ambience", cues=["p44_1_goldie.wav"], lead=1.4),
    45: part(["papa", "goldie"], f"In {LOC['living']}, Papa Bear and Goldie fix the chair.",
             "Medium shot by the fireplace. Papa Bear kneels and taps a nail into the little wooden chair with a "
             "hammer while Goldie holds the chair leg steady, both smiling.",
             "gentle hammer taps, a crackling fire"),
    46: part(["baby"], f"In {LOC['living']}, Baby Bear tries his mended chair.",
             "Medium shot. Baby Bear sits on his mended little wooden chair, bounces on it happily and throws his "
             "paws in the air. [{c1}] He cheers: " + q(46), "living ambience", cues=["p46_1_baby.wav"], lead=1.4),
    47: part(["mama"], f"In {LOC['kitchen']}, Mama Bear serves new porridge.",
             "Medium shot. Mama Bear ladles warm porridge from the big copper pot into four blue bowls on the wooden "
             "table, humming happily.", "ladle clinks, humming, a crackling fire"),
    48: part(["goldie", "baby"], f"In {LOC['kitchen']}, Goldie and Baby Bear eat together.",
             "Medium shot at the wooden table. Goldie and Baby Bear sit side by side eating porridge from blue bowls "
             "and grin at each other. [{c1}] Goldie says: " + q(48), "kitchen ambience",
             cues=["p48_1_goldie.wav"], lead=1.4),
    49: part(["papa"], f"At {LOC['cottage']}, Papa Bear offers to walk Goldie home.",
             "Medium close-up by the open round green door, golden afternoon light. Papa Bear smiles kindly and "
             "holds out his big paw towards someone small. [{c1}] He says: " + q(49), "woods ambience",
             cues=["p49_1_papa.wav"], lead=1.4),
    50: part(["goldie", "papa", "mama", "baby"], f"At sunset in {LOC['woods']}, everyone walks Goldie home.",
             "Wide shot at golden sunset. Goldie walks down the woodland path holding Baby Bear's paw, with Papa "
             "Bear and Mama Bear walking behind them, everyone smiling.",
             "evening birds, footsteps, happy chatter",
             retention=("Keep everyone the same for the whole clip: exactly one girl, Goldie in her red dress, and "
                        "exactly three bears: Papa Bear with glasses and a checked shirt, Mama Bear in a yellow "
                        "apron and small Baby Bear in blue dungarees. Never a copy of anyone.")),
}

NARR_AT = {1: 0.8, 2: 0.8, 7: 0.8, 9: 0.8, 11: 0.8, 13: 0.8, 15: 0.8, 16: 0.8, 18: 0.8, 22: 0.8, 23: 0.8, 27: 0.8,
           29: 0.8, 31: 0.8, 32: 0.8, 38: 0.8, 45: 0.8, 47: 0.8, 50: 0.8}
_BED = {"kitchen ambience": "kitchen_bed", "living ambience": "kitchen_bed", "woods ambience": "woods_bed",
        "meadow ambience": "woods_bed", "deep woods ambience": "deep_bed", "bedroom ambience": "bedroom_bed"}
BEDS = {n: _BED[PARTS[n]["sound"]] for n in PARTS if PARTS[n].get("cues")}
SPOT = {}
SFX = {
    "woods_bed": (24.0, "field recording of sunny woods in the morning, many songbirds singing, leaves rustling in a "
                        "gentle breeze, calm continuous ambience"),
    "deep_bed": (24.0, "field recording of deep quiet woods, wind in tall trees, a distant owl, leaves rustling, "
                       "calm continuous ambience"),
    "kitchen_bed": (24.0, "field recording of a cosy cottage kitchen, a crackling wood fire, birds faintly outside "
                          "the window, calm continuous ambience"),
    "bedroom_bed": (24.0, "field recording of a quiet wooden cottage bedroom, a ticking clock, soft birdsong outside, "
                          "calm continuous ambience"),
}
MUSIC = {
    "theme": (80, "cheerful playful children's music, pizzicato strings, flute, bassoon and glockenspiel, cosy "
                  "storybook morning, instrumental, medium tempo"),
    "woods": (75, "light curious children's music, flute, harp and soft strings, wandering in the woods, a little "
                  "mysterious, storybook, instrumental, medium tempo"),
    "sneaky": (140, "sneaky tiptoe children's music, pizzicato strings, clarinet and soft xylophone, playful and "
                    "mischievous, storybook, instrumental, medium tempo"),
    "bears": (95, "funny suspense children's music, tuba, bassoon, pizzicato strings and timpani, comic and gentle, "
                  "storybook, instrumental, medium tempo"),
    "friends": (90, "warm happy children's music, acoustic guitar, glockenspiel, flute and strings, friendship and "
                    "a happy ending, storybook, instrumental, medium tempo"),
}
MUSIC_AT = {"theme": 1, "woods": 9, "sneaky": 16, "bears": 32, "friends": 42}

POST = {
    "title": "Goldilocks and the Three Bears 🐻🥣 | Full Bedtime Story for Kids | Always Ask First",
    "hook": ("Papa Bear, Mama Bear and little Baby Bear go for a walk while their porridge cools... and they leave "
             "the door open, just a little. 🏡 Goldilocks gets lost in the woods, finds the cottage and tiptoes "
             "inside. Too hot, too cold, JUST RIGHT! 🥣 Then a chair goes CRACK, and she falls asleep in Baby "
             "Bear's bed. What will the three bears say when they come home? 🐻🐻🐻\n"
             "A long, gentle 3D animated fairy tale with read-along English subtitles and a kind ending: Goldie "
             "says sorry, helps fix the chair, and makes three new friends."),
    "lesson": "always ask before you take, and when you make a mistake, say sorry and help fix it.",
    "ages": "3–8",
    "based_on": ('Based on the English fairy tale "Goldilocks and the Three Bears" (public domain), retold with '
                 "original characters."),
    "chapters": {1: "The three bears' porridge", 9: "Lost in the woods", 18: "Too hot, too cold, just right!",
                 23: "The little chair goes CRACK", 29: "Three beds upstairs", 32: "The bears come home",
                 42: "Sorry, and new friends"},
    "th": ("🇹🇭 นิทานภาษาอังกฤษสำหรับเด็ก ฉบับเต็ม 7 นาที มีซับไตเติลภาษาอังกฤษไฮไลต์ทีละคำ เหมาะให้ลูกฟังก่อนนอน"
           "และฝึกภาษา เรื่องโกลดิล็อกส์กับหมีสามตัว ข้อคิด: จะหยิบอะไรต้องขออนุญาตก่อน ทำผิดแล้วขอโทษและช่วยแก้ไข"),
    "hashtags": ["goldilocks", "threebears", "bedtimestory", "kidsstory", "fairytale", "readalong"],
    "tags": ["goldilocks and the three bears", "goldilocks story", "three bears story", "just right",
             "bedtime stories for kids", "fairy tales for kids", "stories with moral", "read along story",
             "english stories for kids", "kids animation", "นิทานภาษาอังกฤษ", "นิทานก่อนนอน", "หมีสามตัว"],
    "thumb": "Goldie tasting the little bowl with a big smile (scene 21), big text \"JUST RIGHT!\"",
    "video": "goldilocks_and_the_three_bears_tela.mp4",
}
