from desk import clock, db


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Harbour Ledger research desk" in response.text
    assert "Tuesday 24 November 2026" in response.text


def test_about_page_lists_the_desks(client):
    response = client.get("/about")
    assert response.status_code == 200
    for desk in ("Local", "Business", "Sport", "Culture"):
        assert desk in response.text


def test_every_page_has_the_footer(client):
    assert "<footer>" in client.get("/").text
    assert "<footer>" in client.get("/about").text


def test_the_demo_articles_are_there(app):
    with app.app_context():
        conn = db.connect()
        try:
            count = conn.execute("SELECT count(*) FROM articles").fetchone()[0]
        finally:
            conn.close()
    assert count == 24


def test_times_are_stored_in_utc(app):
    with app.app_context():
        assert clock.utc_stamp() == "2026-11-24T07:00"
        assert clock.from_utc("2026-11-23T21:40").date().isoformat() == "2026-11-24"


def test_the_ai_can_be_swapped_in_a_test(monkeypatch):
    from desk import ai

    monkeypatch.setattr(ai, "ask_llm", lambda prompt: "a fake answer")
    assert ai.ask_llm("anything") == "a fake answer"
