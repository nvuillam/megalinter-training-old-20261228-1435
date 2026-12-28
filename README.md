# Patchwork

> **Fictional story and code.** Patchwork is the practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/). The company is real, the
> hackathon, the team and this code are invented. Some problems in this repository are deliberate:
> the course teaches how to set MegaLinter up to find them.

Patchwork gathers the open pull requests of all your repositories in one place and suggests who
should review each of them. It won the internal 48-hour hackathon.

## What is inside

- `api/`: the Python service that reads the pull requests and scores the reviewers
- `web/`: the TypeScript page that lists them
- `scripts/`: deployment and backup helpers
- `db/`: the database schema
- `config/`: the settings and the list of reviewers

## Run it

```bash
export PATCHWORK_API_KEY=...
cd api && python -m patchwork.app octo/demo
```

The API will receive the repository name and return the suggested reviewers.

## Configuration

Secrets are never stored in the repository: they are read from environment variables.

| Variable                   | Required | Used for                                   |
|----------------------------|----------|--------------------------------------------|
| `PATCHWORK_API_KEY`        | yes      | Bearer token of the code host API          |
| `PATCHWORK_DIGEST_WEBHOOK` | no       | Daily digest webhook URL, with credentials |

Set them in your shell, or in the secret store of your deployment, never in a committed file.

The design notes are in the [hackathon wiki](https://github.com/oxsecurity/patchwork-hackathon-notes/wiki).
