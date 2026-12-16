# Who Loves You, Little One? (was Big Love, Little One; renamed 16 Dec 2026, D-009): page texts (manuscript v3, story text identical to v2) and alt text.
TITLE = "Who Loves You, Little One?"
SUB = "Big Love from Animal Parents Around the World"
PUB = "Acacia Lantern Little Ones"
PARENT_NOTE = "Do the actions on the floor. At bedtime, do them sitting down."
COPY = [
    "Who Loves You, Little One?",
    "Text and pictures created with AI tools (ChatGPT and Claude) and reviewed by a person.",
    "Copyright © 2026 Acacia Lantern Publishing. All rights reserved.",
    "Published by Acacia Lantern Little Ones. For reading together. Ages 0 to 3.",
    "The map shows where each animal family lives. It is not to scale.",
]
# page: (layout, lines). Each line: (text, style). styles: body, whisper, refrain, prompt, count, sound
STORY = {
 3: [("All around the world,","body"),("big ones love little ones.","body")],
 5: [("Little penguin, little penguin,","body"),("where do you sit?","body"),("On Papa's feet,","body"),("under his tummy.","body"),("Big love, little one.","refrain"),("Can you waddle?","prompt")],
 6: [("Little joey, little joey,","body"),("where do you ride?","body"),("In Mama's pouch.","body"),("Peek out, tuck in.","body"),("Big love, little one.","refrain"),("Can you hop?","prompt"),("One, two, three hops.","count")],
 9: [("Little calf, little calf,","body"),("who keeps you close?","body"),("Mama, with her trunk.","body"),("Auntie and Grandma too.","body"),("Rumble, rumble, rumble.","sound"),("Big love, little one.","refrain"),("Can you swing your trunk?","prompt")],
 10:[("Little pup, little pup,","body"),("where do you float?","body"),("On Mama's tummy,","body"),("like a furry boat.","body"),("Big love, little one.","refrain"),("Can you lie on your back?","prompt")],
 13:[("Little orangutan,","body"),("where are you going?","body"),("Up, up, up the tree,","body"),("holding on to Mama.","body"),("Big love, little one.","refrain"),("Can you hold on tight to me?","prompt")],
 14:[("Little cygnet, little cygnet,","body"),("who carries you?","body"),("Mama does.","body"),("On her back, down the river.","body"),("Big love, little one.","refrain"),("Can you flap?","prompt")],
 17:[("Little cub, little cub,","body"),("where do you sleep?","body"),("In the den with Mama.","whisper"),("Snow outside, warm inside.","whisper"),("Big love, little one.","refrain"),("Can you yawn?","prompt")],
 18:[("And you, little one?","body"),("Who loves you?","body"),("I do.","body"),("I carry you.","body"),("I keep you close.","body"),("I waddle too!","body"),("Big love, little one.","refrain")],
 20:[("Open your arms,","body"),("wide as they go.","body")],
 21:[("Now wrap them around me.","body"),("Big hug!","body"),("Big love, little one.","refrain")],
 22:[("Waddle, hop, flap, yawn.","body"),("Now curl up like the cub.","body"),("Who is on your quilt?","body"),("Big ones and little ones,","body"),("all around you.","body")],
 24:[("Big love, little one.","refrain"),("Goodnight.","body")],
}
# text page settings: start baseline n, left column (1-based), picto key
LAYOUT = {3:(None,None,None),5:(1,1,"waddle"),6:(3,2,"hop"),9:(4,1,"trunk"),10:(3,2,"back"),13:(5,1,"hug"),
          14:(3,2,"flap"),17:(3,1,"yawn"),18:(3,1,None),20:(1,2,None),21:(1,2,None),22:(2,2,None),24:(10,2,None)}
ALT = {
 1:"A penguin father with his chick on his feet.",
 2:"A world map with seven baby animals at their homes: emperor penguin in Antarctica, red kangaroo in Australia, African elephant in Africa, sea otter in the North Pacific, orangutan in Borneo, mute swan in Europe, polar bear in the Arctic.",
 3:"Seven animal parents with their babies.",
 4:"An emperor penguin father stands on the ice; his grey chick peeks out from under his belly, standing on his feet.",
 6:"A red kangaroo mother hops; her joey looks out of her pouch.",
 8:"An elephant mother rests her trunk on her calf; an aunt and a grandmother stand close.",
 10:"A sea otter mother floats on her back with her pup on her tummy.",
 12:"An orangutan mother climbs a tree; her baby clings to her side.",
 14:"A mute swan mother swims down the river with cygnets on her back.",
 16:"A polar bear mother curls around her cub in a snow den.",
 18:"A father carries his toddler, then the two waddle side by side.",
 20:"Father and toddler kneel on the floor, arms open wide, then hug.",
 22:"The toddler curls up in bed under a quilt patterned with the seven animal pairs; the father sits beside.",
 24:"The toddler asleep under the quilt by a small nightlight.",
}
# art map: page -> (art id, part) ; part L/R of a spread or 'full'
ART = {1:("P01","full"),2:("MAP","full"),3:("P03","full"),4:("S04","L"),5:("S04","R"),6:("S06","L"),7:("S06","R"),
       8:("S08","L"),9:("S08","R"),10:("S10","L"),11:("S10","R"),12:("S12","L"),13:("S12","R"),14:("S14","L"),15:("S14","R"),
       16:("S16","L"),17:("S16","R"),18:("S18","L"),19:("S18","R"),20:("S20","L"),21:("S20","R"),22:("S22","L"),23:("S22","R"),24:("P24","full")}
PICTO_ORDER = ["waddle","hop","trunk","back","hug","flap","yawn"]

COMPACT = {20,21}
