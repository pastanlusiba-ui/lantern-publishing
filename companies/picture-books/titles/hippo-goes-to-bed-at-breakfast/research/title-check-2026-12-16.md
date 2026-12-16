# Title check: Hippo Goes to Bed at Breakfast (2026-12-16)

(done by Claude Duet acting as lantern-picture-books-researcher)

Common-rules title check on day one of this run. Searched the exact title, the reversed and shortened forms, and the obvious near-titles (hippo + bed/bedtime). Tools: WebSearch (US web index), Google Books API, Amazon search via WebFetch.

## What I could and could not run

| Search | Result |
|---|---|
| Google Books API (`googleapis.com/books/v1/volumes`), queries `intitle:"hippo goes to bed"`, `"Hippo Goes to Bed at Breakfast"`, `intitle:hippo intitle:breakfast`, `intitle:"bed at breakfast"`, `intitle:"goes to bed at breakfast"` | **Could not run.** Every call returned HTTP 429 (Too Many Requests), with back-off retries over several minutes (the API key-less quota is shared with the other workers in this clone). WebFetch of the same URL also failed. |
| books.google.com feed via WebFetch | Refused (robots). |
| Amazon.com books search `"Hippo Goes to Bed at Breakfast"` via WebFetch | **Could not run** (robots refusal). Becomes a Mr P item: one Amazon Books search before Publish (KDP's own title screen will also show clashes at G7). |
| WebSearch `"Hippo Goes to Bed at Breakfast" book` | No book with this title or with "breakfast" in a hippo title. |
| WebSearch `"Hippo Goes to Bed" picture book` | No exact match. Near titles below. |
| WebSearch `"bed at breakfast" children's book hippo OR "goes to bed at breakfast"` | No match. |
| WebSearch `"Hippo's Bedtime" OR "Hippo Bedtime" picture book` | *Bedtime for Hippo* (below); no *Hippo's Bedtime*. |

## Near titles found (all different words; none has "breakfast")

| Title | Author / publisher, year | Source (checked 2026-12-16) | Risk |
|---|---|---|---|
| *Bedtime for Hippo* | Meagan Abram and Elise Abram, 2023 (ISBN 9781988843759) | https://readings.com.au/product/9781988843759/bedtime-for-hippo--meagan-abram-elise-abram--2023--9781988843759 | Low: shares "hippo" + "bed" only. Keep "breakfast" in every short form. |
| *The Dichotomous Hippopotamus Goes to Bed* | Torin Lee (ISBN 9781952954283) | https://booktopia.com.au/the-dichotomous-hippopotamus-goes-to-bed-torin-lee/book/9781952954283.html | Low-medium: "Goes to Bed" in the same order. Our full title adds "at Breakfast", which is the hook. Do not shorten to *Hippo Goes to Bed* in metadata or ads. |
| *Good Night, Little Hippo* | Bettina Paterson | https://blackwells.co.uk/bookshop/product/Good-Night-Little-Hippo-by-Bettina-Paterson/9780590543460 | Low. |
| *Fiona, It's Bedtime* (A Fiona the Hippo Book) | Zondervan, illus. Richard Cowdrey, 2020 | https://www.readings.com.au/product/9780310767558/fiona-its-bedtime--2020--9780310767558 | Title low. **Art note:** Fiona is a well-known real-zoo hippo character in a bedtime book; our Hippo must not resemble her (avoid-list check at G4, character-sheets 9.4). |
| *Wake Up, Hippo* | Altan | https://www.hoopladigital.com/ebook/Wake-Up-Hippo-Altan/12054099 | Low. |

## Verdict
**No exact or reversed-form clash found in the web index.** *Hippo Goes to Bed at Breakfast* looks free, but two checks are missing: the Google Books API (rate-limited today) and Amazon (blocked). Neither blocks G1: the Researcher retries Google Books at the next session, and Mr P runs one Amazon Books search before Publish (Decisions list). Keep the full title everywhere; never shorten it to *Hippo Goes to Bed*.
