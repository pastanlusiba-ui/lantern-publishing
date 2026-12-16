"""Book content spec: the single source for generators, layout and answer key.
From manuscript/manuscript-v2.md (ChatGPT plan v1, checked and corrected). Offline data only.
Each page: (type, level, instruction, params).
"""
TITLE = "The Big Lantern Activity Book"
SUBTITLE = "100 Puzzles Around the World"
AGES = "Ages 4 to 8"

def M(lv, who, where, size, who_icon, where_icon):
    return ('maze', lv, f"Help {who} get to {where}.", dict(size=size, who=who_icon, where=where_icon))
def D(lv, n, fig):
    return ('dots', lv, f"Join the dots from 1 to {n}.", dict(n=n, fig=fig))
def S(lv, n, scene):
    return ('spot', lv, f"Find {n} differences.", dict(n=n, scene=scene))
def P(lv, unit, L):
    return ('pattern', lv, "Draw what comes next.", dict(unit=unit, L=L))
def C(lv, things, target, n, distract):
    return ('count', lv, f"How many {things} can you find?", dict(target=target, n=n, distract=distract))
def Q(lv, things, icons_):
    return ('sudoku', lv, f"Every row, column and box has each {things} once.", dict(icons=icons_))
def WS(lv, grid, words):
    instr = "Find the words. They go across and down." if lv == 2 else "Find the words. They go across and down and corner to corner."
    return ('words', lv, instr, dict(grid=grid, words=words, diag=(lv == 3)))
def SH(lv, thing, fig, k):
    return ('shadow', lv, f"Which shadow matches {thing}? Circle it.", dict(fig=fig, k=k))
def F(lv, fig, mode):
    instr = {'trace': "Trace the dashed lines to finish the picture.",
             'dots': "Join the dots to finish the picture."}.get(mode, "Draw the missing half.")
    return ('finish', lv, instr, dict(fig=fig, mode=mode))
def CALM(lv, scene):
    return ('calm', lv, "Use your crayons. Take your time.", dict(scene=scene))

STOPS = [
 dict(name="Home and garden", opener="Look around your home. What can you find outside?", hint="I start with the things I know.", pages=[
   M(1, "Glim", "the flower", 6, 'glim', 'flower'),
   D(1, 10, 'wateringcan'),
   S(1, 3, 'garden'),
   P(1, ['leaf', 'flower'], 7),
   C(1, "snails", 'snail', 4, ['leaf', 'pot', 'flower']),
   Q(1, "picture", ['apple', 'leaf', 'flower', 'pot']),
   M(1, "the bee", "the flower", 7, 'bee', 'flower'),
   D(1, 15, 'snail'),
   M(1, "the butterfly", "the garden", 7, 'butterfly', 'flower'),
   CALM(1, 'garden'),
 ]),
 dict(name="Farm", opener="Meet the animals and see what grows on the farm.", hint="I look at each part before choosing.", pages=[
   M(1, "the duckling", "the pond", 8, 'duck', 'pond'),
   D(1, 15, 'hen_full'),
   S(1, 3, 'farm'),
   P(1, ['egg', 'egg', 'leaf'], 8),
   C(1, "eggs", 'egg', 5, ['chick', 'leaf']),
   F(1, 'barn', 'trace'),
   M(2, "the lamb", "its mother", 10, 'sheep', 'sheep'),
   WS(2, 8, ['COW', 'PIG', 'HEN', 'DUCK', 'SHEEP', 'BARN']),
   D(2, 20, 'tractor'),
   M(2, "the chick", "the hen", 10, 'chick', 'hen'),
 ]),
 dict(name="Seaside", opener="Search the shore for shells, rocks and tiny animals.", hint="I look from one side to the other.", pages=[
   M(2, "the crab", "the rock pool", 11, 'crab', 'pool'),
   D(2, 25, 'dolphin'),
   S(2, 5, 'seaside'),
   C(2, "shells", 'shell', 8, ['starfish', 'rock']),
   SH(2, "the crab", 'crab', 4),
   Q(2, "animal", ['crab', 'fish', 'starfish', 'octopus']),
   M(2, "the gull", "its nest", 11, 'gull', 'nest'),
   WS(2, 9, ['CRAB', 'SHELL', 'ROCK', 'GULL', 'BOAT', 'STARFISH']),
   D(2, 30, 'shell'),
   F(2, 'shell', 'dots'),
 ]),
 dict(name="Rainforest", opener="Look beneath the leaves and high among the branches.", hint="I check small spaces as well as big ones.", pages=[
   M(2, "the monkey", "its troop", 12, 'monkey', 'monkey'),
   D(2, 30, 'toucan'),
   S(2, 5, 'rainforest'),
   P(2, ['leaf', 'frog', 'flower'], 8),
   C(2, "frogs", 'frog', 10, ['leaf', 'butterfly']),
   Q(2, "animal", ['toucan', 'sloth', 'frog', 'jaguar']),
   M(2, "the ant", "its nest", 12, 'ant', 'anthill'),
   WS(2, 10, ['FROG', 'LEAF', 'ANT', 'SLOTH', 'TOUCAN', 'JAGUAR']),
   D(2, 35, 'sloth_full'),
   CALM(2, 'rainforest'),
 ]),
 dict(name="Savanna", opener="Search the tall grass where herds gather and roam.", hint="I look twice before making my choice.", pages=[
   M(2, "the zebra", "its herd", 13, 'zebra', 'zebra'),
   D(2, 35, 'giraffe_full'),
   S(2, 5, 'savanna'),
   P(2, ['zebra', 'zebra', 'elephant', 'giraffe'], 11),
   C(3, "zebras", 'zebra', 12, ['lion', 'giraffe']),
   Q(3, "animal", ['lion', 'zebra', 'giraffe', 'elephant', 'ostrich', 'buffalo']),
   M(3, "the elephant calf", "its herd", 18, 'elephant', 'elephant'),
   WS(3, 12, ['LION', 'ZEBRA', 'GIRAFFE', 'ELEPHANT', 'OSTRICH', 'BUFFALO', 'HYENA', 'WILDEBEEST', 'CHEETAH', 'ACACIA']),
   SH(2, "the elephant", 'elephant_full', 4),
   D(3, 40, 'ostrich_full'),
 ]),
 dict(name="Mountains", opener="Follow the rocky paths from the valley to the peaks.", hint="I try a different path when one stops.", pages=[
   M(2, "the marmot", "its burrow", 14, 'marmot', 'burrow'),
   D(2, 40, 'ibex_full'),
   S(3, 7, 'mountains'),
   P(3, ['cone', 'leaf', 'leaf', 'cone', 'cone'], 14),
   C(3, "pine cones", 'cone', 15, ['pine', 'rock']),
   Q(3, "animal", ['ibex', 'marmot', 'eagle', 'hare', 'fox', 'chamois']),
   M(3, "the fox", "its den", 19, 'fox', 'burrow'),
   WS(3, 12, ['IBEX', 'MARMOT', 'EAGLE', 'FOX', 'HARE', 'CONE', 'ROCK', 'CABIN', 'PINE', 'STREAM']),
   D(3, 45, 'eagle_full'),
   F(3, 'cabin_sym', 'grid'),
 ]),
 dict(name="City", opener="Find your way between the buildings and busy streets.", hint="I check all my choices before choosing a path.", pages=[
   M(3, "Glim", "the park", 20, 'glim', 'tree'),
   D(3, 45, 'bus'),
   S(3, 7, 'city'),
   P(3, ['bus', 'bicycle', 'lamp', 'bicycle'], 11),
   WS(3, 12, ['BUS', 'BIKE', 'TRAIN', 'TRUCK', 'TAXI', 'BRIDGE', 'ROAD', 'LAMP', 'BENCH', 'CLOCK']),
   Q(3, "picture", ['bus', 'bicycle', 'clock', 'bench', 'lamp', 'tree']),
   M(3, "the dog", "the park", 21, 'dog', 'tree'),
   WS(3, 13, ['TREE', 'FLOWER', 'FOUNTAIN', 'STATUE', 'GATE', 'DOOR', 'WINDOW', 'ROOF', 'SHOP', 'PIGEON']),
   SH(3, "the bus", 'bus', 5),
   F(3, 'clocktower', 'grid'),
 ]),
 dict(name="Desert", opener="Search the rocks and dunes for signs of life.", hint="I look carefully where shapes seem alike.", pages=[
   M(3, "the fennec fox", "its den", 22, 'fennec', 'burrow'),
   D(3, 50, 'camel'),
   S(3, 8, 'desert'),
   P(3, ['ant', 'rock', 'lizard', 'rock', 'ant'], 14),
   C(3, "lizards", 'lizard', 18, ['rock', 'scorpion']),
   Q(3, "animal", ['camel', 'fennec', 'jerboa', 'scorpion', 'ant', 'lizard']),
   M(3, "the camel", "the water", 23, 'camel', 'oasis'),
   WS(3, 13, ['CAMEL', 'FOX', 'LIZARD', 'ANT', 'JERBOA', 'SCORPION', 'OASIS', 'ROCK', 'DUNE', 'SNAKE']),
   SH(3, "the camel", 'camel', 5),
   WS(3, 14, ['TENT', 'HAT', 'BOOT', 'MAP', 'FLASK', 'ROPE', 'TRACK', 'BAG', 'COMPASS', 'BINOCULARS']),
 ]),
 dict(name="Polar ice", opener="Explore the frozen sea and the land beyond it.", hint="I check every space before deciding I am finished.", pages=[
   M(3, "the polar bear cub", "its mother", 24, 'polarbear', 'polarbear'),
   D(3, 55, 'polarbear_full'),
   S(3, 8, 'polar'),
   C(3, "seals", 'seal', 20, ['fish', 'owl']),
   SH(3, "the walrus", 'walrus_full', 5),
   Q(3, "animal", ['polarbear', 'walrus', 'seal', 'arcticfox', 'owl', 'arctichare']),
   M(3, "the Arctic fox", "its den", 24, 'arcticfox', 'burrow'),
   WS(3, 14, ['BEAR', 'WALRUS', 'SEAL', 'FOX', 'OWL', 'HARE', 'TUSK', 'FLIPPER', 'ICEBERG', 'FISH']),
   F(3, 'owl', 'grid'),
   CALM(3, 'polar'),
 ]),
 dict(name="Night sky", opener="Look up and find what shines beyond the clouds.", hint="I check my work before trying something new.", pages=[
   M(3, "Glim", "the telescope", 25, 'glim', 'telescope'),
   D(3, 60, 'telescope'),
   S(3, 8, 'night'),
   P(3, ['moon', 'star', 'star', 'planet', 'moon'], 14),
   WS(3, 15, ['STAR', 'MOON', 'COMET', 'PLANET', 'ROCKET', 'ROVER', 'CRATER', 'EARTH', 'SATURN', 'ASTEROID']),
   SH(3, "the telescope", 'telescope', 5),
   M(3, "the rover", "the rock", 25, 'rover', 'rock'),
   WS(3, 15, ['TELESCOPE', 'TRIPOD', 'CHAIR', 'LAMP', 'BAG', 'HELMET', 'BOOT', 'DISH', 'CAMERA', 'SATELLITE']),
   F(3, 'rocket', 'grid'),
   CALM(3, 'night'),
 ]),
]

TYPE_NAMES = dict(maze='Maze', dots='Dot-to-dot', spot='Spot the difference', pattern='Patterns', count='Find and count',
                  sudoku='Picture sudoku', words='Word search', shadow='Shadow match', finish='Finish the picture', calm='Calm page')
REQUIRED = dict(maze=22, dots=16, spot=10, words=12, sudoku=8, pattern=8, count=8, shadow=6, finish=6, calm=4)
SEED = 20261216
