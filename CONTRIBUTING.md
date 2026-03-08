# Contributing

Thanks for your interest in contributing! Here's how you can help.

## Adding a New Provider

1. Fork the repo and create a branch: `git checkout -b add-provider-name`
2. Add the provider to `providers.py` in the appropriate tier section
3. Include all required fields: `name`, `tier`, `category`, `endpoint`, `env_key`, `auth_style`, `free_limits`
4. Add optional fields as applicable: `features`, `languages`, `install_command`, `package_name`, `github_url`, `signup_url`
5. If the provider needs an API key, add it to `.env.example`
6. Run `python main.py scan --provider "Your Provider"` to verify it works
7. Run `python main.py report` to regenerate the README
8. Open a PR using the **New Provider** template

## Updating a Provider

If a provider's endpoint, pricing, or features have changed:

1. Update the entry in `providers.py`
2. Test with `python main.py scan --provider "Provider Name"`
3. Open a PR using the **Provider Update** template

## Bug Reports

Use the **Bug Report** issue template. Include:
- Python version and OS
- Steps to reproduce
- Expected vs actual behaviour

## Code Style

- Python 3.11+ (type hints, f-strings)
- Format with `black` (default settings)
- Sort imports with `isort`
- Keep functions short and well-named

## Pull Request Process

1. Ensure `python main.py list` runs without errors
2. Test any new scanner strategies with `python main.py scan`
3. Update CHANGELOG.md
4. One feature/fix per PR
