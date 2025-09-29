# App app

# OTP Page (Flet)

Small Flet-based UI for an OTP verification screen.

## Requirements

- Python 3.9+
- See project dependencies in [pyproject.toml](pyproject.toml) (uses `flet==0.28.3`)

## Install

```sh
poetry install
# or
pip install flet==0.28.3
```

Project layout
   1. pyproject.toml — project metadata and dependencies
   2. .gitignore — ignored files (includes storage/)
   3. src/main.py — main OTP screen entrypoint (contains main)
        starts app with assets dir and registers fonts
    src/test.py — smaller demo page (contains main)
    src/components/components.py — UI components:
        otp_box
        text_box
        box_container
    Assets:
        src/assets/logos/my_logo.png
        src/assets/fonts/Poppins-Regular.ttf (and other Poppins fonts)
Key symbols
    Entrypoints:
        main — app entry for the OTP screen
            run with "flet run --web main.py" or
            "flet run main.py" for native window
        main — demo entry
    Components:
        components.otp_box
        components.text_box
        components.box_container
Notes
    Fonts are loaded from /src/assets/fonts in the app; ensure the assets_dir and paths match when packaging.
    .gitignore already excludes the local storage/ folder.
Contributing
    Open issues or PRs. Keep changes small and focused.
    Update this README if you change run instructions or add new entrypoints.