Changelog
=========


2.1 (unreleased)
----------------

- Fix CICD : Require ``imio.omnia.core >= 2.0``, its first release for Plone 6.2, and
  test against it instead of its deleted ``plone62`` branch, which broke tox.
  [boulch]


2.0 (2026-12-01)
----------------

- Document the plone.meta tox environments in ``DEVELOP.rst``.
  [boulch]

- Fix the example robot test, which tox now runs (``zope-testrunner --all``):
  open the browser in a 1280 x 1024 window, so the login form's button is
  visible and clickable. Ignore the robot test outputs in git.
  [boulch]

- Support Python 3.13 and 3.14: add their classifiers and test Plone 6.2 on
  them.
  [boulch]

- Drop Plone 6.1: the package supports Plone 6.2 and later. Remove the 6.1
  classifier, ``test_plone61.cfg``, ``requirements_plone61.txt`` and
  ``constraints_plone61.txt``. ``requirements.txt`` takes the content of
  ``requirements-6.2.txt``.
  [boulch]

- Declare the packages the code imports in ``setup.py``. Remove
  ``plone.app.dexterity`` and the ``plone.app.contenttypes`` test
  requirement, which the package does not use.
  [boulch]

- Apply the plone.meta pre-commit hooks (pyupgrade, isort, black, zpretty).
  Remove two unused imports.
  [boulch]

- Configure the package with plone.meta: generated ``tox.ini``, pre-commit
  hooks, ``pyproject.toml`` and GitHub Actions workflows. The generated
  ``test-matrix.yml`` (Plone 6.2, Python 3.12) replaces the
  ``plone-package-test-gha.yml`` workflow. Add the Development Status
  classifier, declare the license as ``GPL-2.0-only`` and point the project
  URLs to GitHub.
  [boulch]

- OIA-30: Replace the ``make-accessible`` feature with ``structure-text``
  (« Structurer pour l'accessibilité ») and ``simplify-text``
  (« Faciliter la lecture »). An upgrade step replaces ``make-accessible``
  in the enabled features of existing sites.
  [thomlamb]

- Bump the bundled ``@imiobe/omnia-tinymce`` npm package to 0.4.1.
  [thomlamb]

- Remove the unused ``browser/resources`` git submodule (``ia/omnia-tinymce``).
  The JS bundle comes from the npm package since 1.0, and the submodule's
  private SSH URL broke ``git submodule update`` in buildouts and CI.
  [thomlamb]

- Use native namespace packages (PEP 420). Remove the ``pkg_resources``
  namespace declarations. Use ``importlib.resources`` in ``update_locale``.
  Add the Plone 6.2 classifier.
  [boulch]

- Add ``test_plone62.cfg``, ``requirements-6.2.txt`` and a GitHub Actions
  workflow that runs the tests on Plone 6.2.
  [boulch]

- Format the code with black.
  [boulch]


1.1 (2026-11-16)
----------------

- DELIBE-344: Render the ``omnia-tinymce-config`` viewlet only for users who can use
  the ``@@omnia-api`` proxy. Anonymous pages no longer show the proxy URL and a CSRF token.
  [aduchene]


1.0 (2026-08-03)
----------------

- Build the JS bundle from the published `@imiobe/omnia-tinymce` npm package (pinned to 0.3.0) instead of the git submodule sources.
  [thomlamb]


1.0a4 (2026-04-03)
------------------

- Update the JS bundle.
  [aduchene]


1.0a3 (2026-04-03)
------------------

- Load imio.omnia.core ZCML.
  [aduchene]


1.0a2 (2026-04-03)
------------------

- Re-release because ZCML files were lacking.
  [aduchene]


1.0a1 (2026-04-03)
------------------

- Initial release.
  [duchenean]
- Added TinyMCE AI plugin with 7 text actions: generate, expand, improve,
  reduce, correct, translate, and make accessible.
  [duchenean]
- Added toolbar button, context menu entry, and keyboard shortcuts for
  triggering AI actions on selected text.
  [duchenean]
- Added floating panel with two display modes: ``inline`` (near selection)
  and ``blur`` (centred with overlay), with configurable width.
  [duchenean]
- Added translation support with 6 languages (fr, nl, de, en, es, it) and
  configurable default target language.
  [duchenean]
- Added control panel tab (``@@omnia-tinymce-settings``) in the shared
  Omnia settings UI: per-feature enable/disable, toolbar/context menu/shortcut
  toggles, translation languages, and panel display settings.
  [duchenean]
- Added viewlet config bridge injecting Omnia settings into TinyMCE init
  via monkey-patched ``tinymce.init``.
  [duchenean]
- Added TinyMCE plugin registration via ``plone.custom_plugins`` and CSS
  bundle via ``plone.bundles/omnia-tinymce`` with Tailwind CSS scoped to
  ``[data-omnia]``.
  [duchenean]
- Added clean uninstall removing plugin registrations and CSS bundle.
  [duchenean]
- Added i18n support (en, fr).
  [duchenean]
