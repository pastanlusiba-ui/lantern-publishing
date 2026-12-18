"""Alt text for Hippo Goes to Bed at Breakfast (EPUB). Pictures described from the final art (G5 preview, 18 Dec 2026).
Each alt = the words printed on that page, then what the picture shows."""
PIC = {
 0: "Front cover. Hippo's head peeps out of the river at sunrise, one eye half open, while a hadada ibis lands beside her with its wings spread.",
 1: "Title page. Hippo's head shows above the water, eyes closed.",
 2: "Copyright page.",
 3: "A small fish swims across a plain cream page.",
 4: "Night on the river. A full moon shines over a fig tree where birds and monkeys sleep among hanging weaver nests.",
 5: "A big grey-mauve hippo stands on the bank under the night sky, munching a mouthful of grass.",
 6: "Close up, Hippo opens her mouth in an enormous yawn against a pink and orange dawn sky.",
 7: "Hippo lies low in the river, with only her ears, eyes and nose above the water.",
 8: "Morning. Hippo lies in the water with her eyes shut and only her head showing.",
 9: "Three hadada ibises stand on the bank with their wings spread and beaks open, shouting.",
 10: "Yellow weaver birds sit on a branch hung with woven grass nests.",
 11: "More weavers chatter on the branch. Below, Hippo peeps out of the water with a strand of grass on her nose.",
 12: "Vervet monkeys sit in a fig tree, eating figs.",
 13: "A fig lands in the water next to Hippo, then another lands right on top of her head.",
 14: "A line of elephants drinks at the river. The smallest one sprays a long arc of water.",
 15: "The spray comes down on Hippo as she sits in the river, a fig floating beside her.",
 16: "Hippo's huge open mouth fills the page as all the morning noises pile up above her.",
 17: "The ibises, a weaver bird, a monkey holding out a fig and the small elephant all stop still.",
 18: "Under the brown river water, light comes down in wobbly bands.",
 19: "Hippo sleeps on the riverbed with her eyes shut while a small fish swims up to her nose.",
 20: "Under the water, Hippo pushes up off the riverbed, eyes shut. Up on the bank, ibises and monkeys go about their day.",
 21: "Still asleep, Hippo floats up, breathes and sinks again, while elephants walk along the bank above.",
 22: "Evening. Ibises fly across an orange sky towards a fig tree where the monkeys are curling up to sleep.",
 23: "Close up under the water, Hippo opens one eye.",
 24: "At dusk Hippo stands in the shallows taking a huge breath. Behind her, two smaller, paler shapes of Hippo show her growing as she breathes in.",
 25: "Hippo is puffed up rounder than ever, under the night sky, beside a tree.",
 26: "A small monkey sleeps curled on a branch, holding half a fig. Below, Hippo breathes out softly through her nose.",
 27: "Weaver nests and a sleeping ibis are above. Below, Hippo creeps along, trying to walk on her toes.",
 28: "At night Hippo tiptoes along the bank past the ibises in their tree, the weavers in their nests and the small monkey, asleep.",
 29: "She walks past the elephants, asleep on their feet, to the water, where a little fish swims.",
 30: "The night sky over the river.",
 31: "Under a full moon, Hippo munches grass on the bank.",
 32: "Real hippo facts. A small picture of Hippo walking along the riverbed under the water.",
}
DESC = ("Hippo has munched grass all night under the moon. Now the sun is up, and it's her bedtime. "
        "But the river is waking: ibises shout, weavers chatter, monkeys drop figs and elephants spray. "
        "A funny, joining-in read-aloud for ages 3 to 7 that winds down to a gentle goodnight, with real hippo facts at the back.")
def alts(pagetxt, copy, facts):
    words = {1: ["Hippo Goes to Bed at Breakfast"], 2: list(copy),
             32: ["Real hippos."] + list(facts) + ["Stay safe: Hippos are wild animals and can be dangerous. Only ever watch them from far away, with a grown-up."]}
    for (n, side), t in pagetxt.items(): words[2 * n + 2 + (side == "R")] = t
    out = []
    for i in range(33):
        w = " ".join(words.get(i, [])) if i else "Hippo Goes to Bed at Breakfast."
        out.append((f"Page text: {w} " if w else "") + "Picture: " + PIC[i])
    return out
