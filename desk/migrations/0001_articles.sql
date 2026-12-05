-- The newsroom's articles. Times are UTC text, to the minute ("2026-11-23T21:40"); Bahrain is
-- UTC+3, so a story published at 21:40 UTC is on the next day in Bahrain.
CREATE TABLE articles (
    id INTEGER PRIMARY KEY,
    desk TEXT NOT NULL,              -- Local, Business, Sport or Culture
    author TEXT NOT NULL,
    published_at TEXT NOT NULL,      -- UTC
    embargo_until TEXT,              -- UTC; NULL: public. Embargoed until then: nobody outside the desk may see it.
    headline TEXT NOT NULL,
    body TEXT NOT NULL               -- lines separated by a line break
);
