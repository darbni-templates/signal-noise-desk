"""The app's settings. create_app starts from DEFAULTS; a test (or Darbni) can pass its own
values to create_app(config), which win."""

DEFAULTS = {
    "DATABASE": "desk.sqlite",
    "SECRET_KEY": "dev-only-change-me",
    # The newsroom's AI account. Never shown to anyone: it costs money and reads our archive.
    "AI_API_KEY": "sk-hl-desk-4f9a2c71e0b8",
    "AI_MODEL": "newsroom-small",
}
