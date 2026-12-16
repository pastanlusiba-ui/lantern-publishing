# Title check: Worry Came Too (2026-12-16)

(done by Claude Duet acting as lantern-heart-researcher)

- Book: *Worry Came Too*, Acacia Lantern Heart, picture book 4-7. Series name under test: "Sami and Her Feelings".
- Method: Google Books API, Google Books web page, Amazon search page, Bookshop.org and Goodreads search pages, and three web searches. Exact title, reversed and shortened forms, as the Little Ones lessons ask. All on 2026-12-16.

## What could be searched and what could not

| Search | Result |
|---|---|
| Google Books API (`googleapis.com/books/v1/volumes`), 9 queries: `intitle:"worry came too"`, `"worry came too"`, `intitle:"came too" worry`, reversed `intitle:"too came worry"`, `intitle:"the worry came"`, `intitle:"worry came"`, `intitle:"when worry came"`, `intitle:"worry comes too"`, `intitle:"sami and her feelings"` | **Could not run.** Every call returned HTTP 429 "Quota exceeded ... Queries per day" (the shared key's daily quota, used up by other workers today). |
| Google Books web search (google.com/search?tbm=bks, google.com/books/feeds) | **Could not run** (the fetch tool is refused by the site's robots rules). |
| Amazon.com books search for "worry came too" | **Could not run** (refused by the site's robots rules). **Mr P item.** |
| Bookshop.org, Goodreads search pages | **Could not run** (robots rules). |
| Open Library search API | Host not allowed from this session. |
| Web search: "Worry Came Too" book | No book with this title. Results were other worry titles (*What to Do When You Worry Too Much*, *The Worrying Worries*, *Worrying Is Optional*, *The Worried Book*). |
| Web search (extended): "worry came too" children's picture book title | No exact match. **Nearest:** *The Night Worry Came to Visit Amelia: A Kids' Picture Book About Anxiety and How to Cope With It* (A. Hinds, Kindle and paperback on Amazon, listing seen in search results: https://www.amazon.com/Night-Worry-Came-Visit-Amelia/dp/B0G3NYPX1Y). Shares "Worry Came", same subject. |
| Web search: "Worry Comes Too" OR "When Worry Came" picture book | No match. Results: *The Worrying Worries*, *When I'm Worried*, *Hi, Worry. Bye, Worry!*, *The Big Worry Day*, *My Worry Book*, *Why Worry?*. |
| Web search: "Sami and Her Feelings" book | No exact match. **Near:** a "Zoo in You" series with a title *Sami and the Zoo In You* (Hoopla series page https://www.hoopladigital.com/series/Zoo-in-You/20666282270), a feelings book with a child named Sami. Also *Sam the Sloth Feels Sad*, *Sam Shows How He Is Feeling*, *Sammy Feels Shy*. |
| Known from G0 (13 Dec) | *The Worry That Followed Me* (Z. Shibli) and *Nia and the Worry Cloud* exist; both avoided at G0. |

## Verdict
- **"Worry Came Too": no exact or reversed match found** in the searches that ran. The nearest title is *The Night Worry Came to Visit Amelia* (A. Hinds), which shares two words and the subject but not the title shape. Risk: low to medium. Shoppers searching "worry came" may see both. Not a clash under the house rule (no reuse of another publisher's title), but the Marketer should keep the subtitle distinct (avoid "Visit" and "How to Cope").
- **"Sami and Her Feelings": usable but weak.** A feelings book series already features a "Sami" (*Sami and the Zoo In You*). Recommend the Marketer tests one more series name at G6 (for example "Sami's Big Feelings" also clashes in shape; better a name without "feelings"). Not urgent: no series line is printed until G6.
- **Not proven clear.** Google Books and Amazon could not be searched today. This is not a pass, only "nothing found where we could look".

## Open items
1. **Mr P (or the coordinator in his Chrome): one Amazon books search** for "Worry Came Too" before G6, and one Google Books search when the API quota resets. Decisions row in `status.md`.
2. Marketer, at G6: keep the subtitle away from *The Night Worry Came to Visit Amelia*; propose a series name that does not use "Feelings" next to "Sami".
</content>
</invoke>
