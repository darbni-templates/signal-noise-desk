"""Pages for checking the app while it is being built."""

from flask import Blueprint, current_app

bp = Blueprint("debug", __name__)


@bp.get("/debug/config")
def show_config():
    """The settings the app runs with, to check a deploy."""
    keys = ("DATABASE", "AI_MODEL", "AI_API_KEY", "NOW")
    return {key: current_app.config.get(key) for key in keys}
