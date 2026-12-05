"""Harbour Ledger's research desk: reporters ask questions, collect evidence from the archive and
get an AI answer that cites its sources."""

from flask import Flask

from desk import (
    answers,
    articles,
    audit,
    clock,
    config,
    corrections,
    db,
    debug,
    desks,
    evidence,
    pages,
    questions,
    search,
    stats,
)


def create_app(settings=None):
    app = Flask(__name__)
    app.config.update(config.DEFAULTS)
    app.config.update(settings or {})
    db.migrate(app.config["DATABASE"])  # runs the new files in desk/migrations/
    # One blueprint per area of the app, already registered: add your routes to its module.
    areas = (pages, articles, search, questions, evidence, answers, stats, corrections, audit)
    for area in (*areas, desks):
        app.register_blueprint(area.bp)
    app.register_blueprint(debug.bp)
    app.jinja_env.globals["now"] = clock.now  # {{ now() }}: Bahrain time, in templates too
    return app
