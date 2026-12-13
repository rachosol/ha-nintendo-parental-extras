# Maintaining

- **Languages.** The README exists in ten languages, like HyperShield: English
  (`README.md`), Español, Português, Français, Deutsch, Italiano, 简体中文,
  日本語, 한국어 and Русский (`docs/i18n/README.<lang>.md`). Every README has
  the same language switcher line, in that order. Release notes are written in
  the same ten languages.
- **Icon.** Every README starts with the logo (`assets/logo.png`) above the title.
- **Translations of entity names** live in
  `custom_components/nintendo_parental_extras/translations/` (en, es, pt-BR, fr,
  de, it, zh-Hans, ja, ko, ru); `strings.json` is the English source.
- **Tests.** `pytest -q tests` covers the activity tracker, which has no Home
  Assistant imports. Run it before every release.
- **Compatibility.** The integration reads `entry.runtime_data.api.devices` of
  the core `nintendo_parental_controls` integration. After every Home Assistant
  update, check that the entities still change while a console is played.
- **Release.** Bump `version` in `manifest.json`, tag `vX.Y.Z`, publish a GitHub
  release with notes in the ten languages.
