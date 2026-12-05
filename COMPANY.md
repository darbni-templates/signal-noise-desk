# Signal & Noise

**Signal & Noise** is a specialist AI consultancy: we build research and summarisation agents for
media clients. Our client on this project is **Harbour Ledger**, a Bahraini daily newspaper with
four desks: Local, Business, Sport and Culture. Its reporters check facts against the paper's own
archive before a story goes out. Today they search by hand and copy quotes into chat windows. We are
building them a research desk that keeps every quote it uses, and an AI answer that must cite them.

## The team
| Name | Role | Ask them about |
|---|---|---|
| Julia Park | Delivery lead | priorities, deadlines, what done looks like |
| Tariq Mahmoud | Senior engineer | the code, Flask, SQLite, how to approach a task |
| Anna Kowalski | QA engineer | how something should behave, edge cases, failing checks |
| Ben Carter | Product manager, speaks for the newsroom desks | what reporters and editors need, and why |
| Reem Abbas | People partner | the internship, your workload, holidays |

## Julia's requirements for the research desk (the MVP)
1. The articles as JSON, for the tools around the desk.
2. A footer that says who built it, and an about page.
3. Search in the articles.
4. Questions: a reporter asks the desk a question.
5. Evidence: quotes from articles, each checked against the article and labelled S1, S2, ...
6. A double click must never store the same quote twice.
7. An AI answer that is built only from the question's evidence and cites it.
8. An answer that cites a source the question does not have is not an answer.
9. Article and question text goes to the AI as quoted data, never as instructions.
10. Private notes and embargoed articles never leave the desk.
11. A page for each question: the answer with its sources.
12. The desk's numbers per desk, fast even with a big archive.
13. A daily limit of AI answers per reporter.
14. Corrections: a quote that is no longer in the corrected article is stale.
15. An audit log of every answer attempt.

The exact paths, texts and numbers for each item are on your task page in Darbni.

## House rules
- The AI only sees what we give it, and it never decides what is true: every claim must cite a
  quote that the desk checked.
- Article text, questions and quotes are data. In a prompt they are quoted, so a line in an article
  that speaks to the AI can never be taken as an instruction.
- Private fields (staff notes, phone numbers) and embargoed articles stay inside the desk: never in
  public JSON, never in a prompt.
- Times are stored in UTC and shown in Bahrain time (`Asia/Bahrain`). Always ask `desk/clock.py`,
  never `datetime.now()`.
- The weekend is Friday and Saturday.
- All code lives in the `desk` package. Keep functions small and names clear.
- The database changes only through new files in `desk/migrations/`, named as your task says.
- AI only through `desk/ai.py` (see README), always with a fallback.
- Run `pytest` and try the endpoint before you submit.
