# Title check: The Rooftop Detectives: The Case of the Missing Mango Cake

Done by Claude Duet acting as lantern-stories-market-researcher. Date checked: 2026-12-16.

## What was searched
| # | Search | Tool | Result |
|---|---|---|---|
| 1 | Google Books API, exact title, series name, reversed and shortened forms (`"Rooftop Detectives"`, `intitle:"rooftop detectives"`, `"Missing Mango Cake"`, `"Detectives on the Rooftop"`, `intitle:"Case of the Missing Cake"`) | curl to googleapis.com/books/v1 | **Not run.** Every call returned HTTP 429 "Quota exceeded ... Queries per day" (shared key). Retry tomorrow or route to Mr P. |
| 2 | Open Library title search (fallback) | curl | **Not run.** Host refused by this environment's network settings. |
| 3 | Amazon books search `"rooftop detectives"` | WebFetch | **Not run.** amazon.com refuses automated fetches (robots). Mr P item. |
| 4 | Web search `"Rooftop Detectives" book` | WebSearch | No book or series of this name. Nearest: *Rooftoppers*, Katherine Rundell, 2013, ages 8-12 (Simon & Schuster US; library record https://catalog.eulesstx.gov/Record/18609, bookbot https://bookbot.com/g/259963). |
| 5 | Web search `"The Rooftop Detectives" OR "Rooftop Detective" middle grade novel series` | WebSearch | No match in Kirkus, Book Riot, Penguin Random House or NYPL lists returned. |
| 6 | Web search `"Missing Mango Cake" children's book` | WebSearch | No match. Near subtitles: *Case of the Missing Cake* (The Casagrandes Chapter Book #1, Scholastic, 2021) https://www.scholastic.ca/our-books/book/case-of-the-missing-cake-9781338775549 ; *Not an Alphabet Book: The Case of the Missing Cake* (Eoin McLaughlin, Walker Books) https://walkerbooks.com.au/book/9781406390759 |
| 7 | Web search `"Case of the Missing Mango" book` | WebSearch | No match. Unrelated: *Dreadilocks and the Mystery of the Missing Mangos* (OverDrive listing); *The Mango Monster* (picture book). |

## Findings
1. **Series name "The Rooftop Detectives":** no book or series found by web search. *Rooftoppers* (Rundell) shares the word "rooftop" and the age band but is a different title, a fantasy-adventure, not a detective series. Low risk of confusion; keep.
2. **Subtitle "The Case of the Missing Mango Cake":** "The Case of the Missing ___" is a common formula. Two books use "The Case of the Missing Cake" (a chapter book tied to a TV brand, and a picture book). "Mango" makes ours distinct, and the series name leads. Low risk; keep, but never shorten the subtitle to "The Case of the Missing Cake" in metadata or keywords.
3. **Gaps:** Google Books API (quota) and Amazon (blocked) were not searched. These are the two checks the house rule asks for, so the result is **provisional**.

## Recommendation
Keep the working title and series name. Before G6, Mr P (or an agent with a working Google Books quota) runs the Amazon books search for "Rooftop Detectives" and "Missing Mango Cake", and the Google Books API search is re-run when the quota resets. KDP's own title screen at G7 is the last check.
