## What does this PR do?

<!-- Brief description -->

## Type of change

- [ ] New provider
- [ ] Provider update (endpoint, pricing, features)
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation

## Checklist

- [ ] `python main.py list` runs without errors
- [ ] `python main.py scan --provider "Name"` passes (if applicable)
- [ ] Updated CHANGELOG.md
- [ ] Added API key to `.env.example` (if new provider needs one)

### Maintainer Review & Disclosure Checklist
- [ ] Affiliation disclosed (maintainer, founder, contributor, or independent user)
- [ ] License and hosted/paid API boundary clearly stated (distinguish open client/SDK code from proprietary hosted services)
- [ ] Canonical HTTPS URL verified (no ephemeral quick tunnels or unpinned archive tarballs)
- [ ] Ran `python3 main.py report` (or `python3 main.py generate` where applicable), verified `python3 main.py list` and `python3 -m pytest -q` / CI smoke checks pass locally
