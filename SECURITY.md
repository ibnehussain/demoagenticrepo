# Security Policy

## Supported versions
Only the latest code on the `main` branch receives security fixes.

## Reporting a vulnerability
**Do not report security problems in public issues, pull requests or discussions.**

1. Go to the repository's **Security** tab.
2. Select **Report a vulnerability** to open a private report.

If that button is not available, open an issue asking the maintainer (@ibnehussain) for a private contact. Do not include any details of the vulnerability.

Please include:
- A description of the problem and its impact
- Steps to reproduce, or a proof of concept
- The affected file, endpoint or commit
- A suggested fix, if you have one

## What to expect
This is a personal project, so response times are best effort. We aim to:
- Acknowledge your report within 7 days
- Share an assessment and next steps within 14 days
- Tell you when a fix is released, and credit you if you wish

Please allow time for a fix before disclosing the issue publicly.

## Scope
In scope: the Flask backend, the frontend and the GitHub Actions workflows in this repository.

Out of scope: vulnerabilities in Open-Meteo or in third-party packages themselves (report those to their maintainers), and denial-of-service testing against live services.

## Running the app safely
`python app.py` starts Flask's development server with debug mode enabled. It is for local use only. Do not expose it to a network or use it in production.
