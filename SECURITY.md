# Security Policy

## Scope
This repository is documentation and small educational examples. The main
security risks are: leaked credentials in contributions, malicious example
code, and misleading guidance about handling secrets or untrusted data.

## Reporting
Please do **not** open a public issue for security problems (e.g. a leaked
[API](GLOSSARY.md#api-application-programming-interface) key in the repo, or example code that exfiltrates data). Use GitHub's
private vulnerability reporting for this repository if enabled, or contact
the maintainers privately. Include where you found it and how to reproduce.

If you find your own credential committed anywhere: revoke/rotate it first,
then report — removing it from git history alone does not un-leak it.

## Guidance for contributors and readers
- Never commit API keys, tokens, or private data; examples read secrets
  from environment variables only.
- Treat model outputs, retrieved documents, and third-party [MCP](GLOSSARY.md#mcp-model-context-protocol)
  (Model Context Protocol) servers as untrusted input — see
  `docs/09-evaluation-safety-observability.md`.
- Review example code before running it, as with any code from the internet.

## Response
Maintainers will acknowledge reports, remove exposed secrets from the
repository where feasible, and credit reporters who wish to be named.
