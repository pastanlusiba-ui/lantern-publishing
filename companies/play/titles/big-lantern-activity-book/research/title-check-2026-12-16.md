# Title and character-name check, 16 Dec 2026

(done by Claude Duet acting as lantern-play-researcher)

Working title: *The Big Lantern Activity Book: 100 Puzzles Around the World for Ages 4-8*. Mascot: **Glim** the firefly.

## What was searched (all 2026-12-16)

| Search | Tool | Result |
|---|---|---|
| Google Books API, exact title, `intitle:"lantern activity book"`, `intitle:"big lantern"`, `intitle:glim firefly`, `"glim the firefly"`, `"100 puzzles around the world"` | `https://www.googleapis.com/books/v1/volumes?q=...` | **Not run**: every call returned HTTP 429 "Quota exceeded ... Queries per day" (shared anonymous quota). Retried once after 20 s, same. |
| books.google.com search page | WebFetch | **Blocked** (robots_disallowed). |
| Amazon books search `big lantern activity book` | WebFetch amazon.com/s | **Blocked** (robots_disallowed). Becomes a Mr P item. |
| Web search: "Big Lantern Activity Book" (exact) | WebSearch | **No book with this title.** Results were lantern-craft pages (Lunar New Year crafts, Carlsen *My Lantern Craft Book*). |
| Web search: "Lantern Activity Book" kids puzzles (shortened) | WebSearch | No activity book by this name. Only craft and festival pages. |
| Web search: reversed/near forms, "100 puzzles" "around the world" ages 4-8 | WebSearch | Nearby titles exist but none clash: *Around the World in 80 Puzzles* (Rae, Simon & Schuster, 9781398815124); *National Geographic Kids Puzzle Book of the World*; *Puzzle Book for Kids Ages 4-8: 100 Fun Mazes, Connect the Dots, Spot the Differences...* (Activity Books Miracle, 9781648420382). The subtitle "100 Puzzles Around the World" is generic and close to these; keep the main title distinctive. |
| Web search: "Glim" firefly children's book character | WebSearch | **Found a near clash:** *Alaska Bear and Glim the Fire Fairy* (Alaska Bear Books, 2 June 2026, 30 pp picture book, ages 3-5). Glim there is "a small fire fairy ... who worries that her light is dimmer than the other fairies'" (thegreatbritishbookshop.co.uk product page, fetched 2026-12-16). |
| Web search: "Glim" character kids toy/cartoon | WebSearch | No toy or cartoon called "Glim". Nearby brands: *Glimmies* light-up figures (toywiz.com listings), *Glo Pals*, *Glo Friends*, *Glimmer the Glowing Unicorn* (Snugshine). None is "Glim". |

Sources: https://www.thegreatbritishbookshop.co.uk/products/alaska-bear-and-glim-the-fire-fairy ; https://www.simonandschuster.com/books/Around-the-World-in-80-Puzzles/Rae/9781398815124 ; https://blackwells.co.uk/bookshop/product/Puzzle-Book-for-Kids-Ages-4-8-100-Fun-Mazes-Connect-the-Dots-Spot-the-Differences-Puzzles-Word-Searches-and-More-Hardcover-by-Activity-Books-Miracle/9781648420382 ; https://toywiz.com/glimmies-lumix-figure/ (all checked 2026-12-16).

## Findings
1. **Title:** no book found called *The Big Lantern Activity Book* or *Lantern Activity Book*. Clear on the web search. Not checked on Amazon or Google Books (both blocked or out of quota).
2. **"Lantern" naming question** (Group Head of Ops G0 condition 3, Marketer option 3) is a brand decision for Mr P and is not settled by this check.
3. **Glim:** a 2026 self-published picture book uses "Glim" for a small fire fairy whose light is dim. Ours is a firefly guide in an activity book, so the species, format and role differ, and "glim" is an ordinary English word (a light). It is not a famous character and we found no trademark. Risk: **low to medium** (a parent could see two small glowing "Glim" characters for young children in 2026). Recommendation: keep Glim for the build (one find-and-replace if changed), and let Mr P choose between keeping it and a fallback such as "Glimmo" or "Pip the firefly" [fallbacks not yet searched].

## Open for Mr P
- Run one Amazon books search for "Big Lantern Activity Book" and "Glim firefly" (our tools are blocked) before G7.
- Decide: keep "Glim" (recommended) or rename.
