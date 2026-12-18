"""Alt text for Our Solar System, Planet by Planet (EPUB). Pictures described from the storyboard and the final art (G5 build, 18 Dec 2026).
Each alt = the words printed on that page, then what the picture shows."""
SPREAD = {  # (left page, right page)
 1: ("A chart of the Sun's family. The Sun is a big yellow curve at the far left edge, with Mercury, Venus, Earth and Mars on a curved line. A small inset shows a child standing on Earth.",
     "The line of planets goes on: the dotted asteroid belt, giant Jupiter, ringed Saturn, tipped Uranus and Neptune, then the dotted Kuiper Belt. Sizes and distances are not to scale."),
 2: ("Part of a huge white-yellow Sun fills the page from the left edge.", "Dark space beside the Sun. A small inset shows a plant and a child's arm in sunlight."),
 3: ("Dark space beside Mercury.", "Grey-brown Mercury, covered in craters, half lit and half dark, with thermometer pictures for the hot sunny side and the cold dark side."),
 4: ("Dark space beside Venus.", "Venus, pale cream-yellow with soft cloud bands."),
 5: ("Earth, large, showing Africa and Europe under white swirling clouds.", "A small grey Moon, far from Earth. The distance is not to scale."),
 6: ("Dark space beside the Moon.", "The grey Moon with its dark patches. Below it, a strip of eight Moon phases, from new Moon to full Moon and back."),
 7: ("A rusty bicycle, and a small round picture of Olympus Mons, a broad, low volcano.", "Rust-orange Mars with darker patches and a white polar cap."),
 8: ("Lumpy rocks of many shapes, spread far apart, crossing the page.", "More rocks, and round grey Ceres, larger than the others. The rocks are drawn much closer together than they really are."),
 9: ("Dark space beside Jupiter.", "Huge Jupiter, with cream and rust bands and the deep orange-red Great Red Spot, cut by the page edges."),
 10: ("A small picture of Saturn's rings seen from the side, as a thin line.", "Saturn, tilted, with wide bright rings, a dark gap in the rings and the rings' shadow on the planet."),
 11: ("Dark space beside Uranus.", "Pale blue-green Uranus tipped on its side, with faint upright rings, a dotted axis line and a curved arrow showing its spin."),
 12: ("Greenish-blue Neptune with thin white clouds.", "Streamline arrows sweep across the page, showing Neptune's fast winds."),
 13: ("A line-up of dwarf planets next to our Moon for size: Pluto, Ceres, Eris, egg-shaped Haumea and Makemake.", "Reddish-tan Pluto with its pale heart-shaped plain."),
 14: ("A comet crossing the page with two tails, one curved and one straight, both pointing away from the Sun.", "A chart of the far edge: Neptune's orbit, the dotted Kuiper Belt and the pale dotted Oort Cloud, marked possible."),
 15: ("A boy holds a grape-sized Earth beside small model planets, and a girl in a wheelchair holds a soccer ball the size of model Jupiter.",
     "A table of model sizes beside planets drawn next to everyday objects such as melons and oranges, with ringed Saturn. At the right edge, a doorway with a curve of the Sun too big to fit."),
 16: ("A make-believe dotted road curves from Earth past the Moon to Mars. Not to scale.", "A table of travel times. Below, a car carrying a woman and a boy drives along the dotted road, with small spacecraft on curved paths beside it."),
 17: ("The Webb space telescope with its gold six-sided mirrors above a dish radio telescope in South Africa, where a child stands looking. A small round picture shows a six-wheeled Mars rover.", "A field of low antennas in Australia with a girl standing beside them, and a sample capsule coming down under a parachute."),
 18: ("A review page in deep space with the title and text for this spread. The picture is not in place yet.", "A fact box and a note that this spread is on hold for review."),
 19: ("A night park. A woman and two children, one in a wheelchair, sit on a blanket on the grass and look up at a thin crescent Moon and stars.", "The night sky goes on above grass, trees and a path."),
 20: ("A quiz page with four small round pictures: the Sun, Venus, Saturn and tipped Uranus, each with a question.", "Four more quiz pictures: rusty Mars, Jupiter, the Moon and a comet, with an upside-down answer box at the bottom."),
}
PIC = {0: "Front cover. On dark blue space, the eight planets sweep in a curved line from lower left to upper right, lit from a yellow Sun at the left edge, with the asteroid belt between Mars and Jupiter. The company name sits on a cream band at the bottom.",
       1: "Title page. A small drawing of ringed Saturn and the Acacia Lantern Discover lantern logo.",
       2: "Copyright page.",
       3: "Contents page, under a row of the eight planets in order.",
       44: "Glossary page.", 45: "Glossary page, continued.", 46: "Index page.", 47: "How we checked this book.", 48: "About Acacia Lantern Discover, with the lantern logo."}
for n, (l, r) in SPREAD.items(): PIC[2 * n + 2] = l; PIC[2 * n + 3] = r
def alts(pagetxt, cover_words):
    out = []
    for i in range(49):
        words = " ".join(cover_words) if i == 0 else " ".join(t for t in pagetxt.get(i, []) if t)
        words = " ".join(words.split())
        out.append((words + " " if words else "") + "Picture: " + PIC[i])
    return out
