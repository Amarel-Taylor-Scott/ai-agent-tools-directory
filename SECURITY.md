# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

1. **Do not** open a public issue
2. Email **security@tayloramarel.com** with details
3. Include steps to reproduce if possible

We will acknowledge receipt within 48 hours and aim to release a fix within 7 days for critical issues.

## Scope

This project stores API keys in `.env` files (gitignored). The main security concerns are:
- Accidental commit of `.env` files containing API keys
- Injection via provider names or endpoints in exported HTML

## Best Practices

- Never commit `.env` files
- Rotate any API keys that may have been exposed
- Review exported HTML files before sharing publicly
