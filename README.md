# Temenara: repository

This repository holds Temenara, a Claude plugin that helps therapists, counsellors and psychotherapists in private practice run the business side of their work. It is Apache-2.0 licensed.

## Layout

| Path | What it is | Submitted to the marketplace |
| --- | --- | --- |
| `temenara-starter/` | The free plugin: skills, agents, commands, config, README, licence | Yes, this folder only |
| `temenara-practice/` | The paid add-on plugin, same layout | Yes, this folder only |
| `.claude-plugin/marketplace.json` | Marketplace entry pointing at both plugins | Used for marketplace install |
| `docs/` | Project notes, validation report, handoffs | No |
| `dev-tools/` | Developer-only tooling and private reference data | No |
| `assets/` | Brand images used for listings | No |
| `.github/` | Repository workflows | No |

Plugin documentation for users lives in [temenara-starter/README.md](temenara-starter/README.md) and [temenara-practice/README.md](temenara-practice/README.md). Security reports: [temenara-starter/SECURITY.md](temenara-starter/SECURITY.md).

Keep developer files, `CLAUDE.md` and `docs/` outside the two plugin folders. Nothing in this repository should hold client data, real credentials or details of a real practice.
