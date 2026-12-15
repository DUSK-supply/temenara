# Temenara: repository

This repository holds Temenara, a Claude plugin that helps therapists, counsellors and psychotherapists in private practice run the business side of their work. It is Apache-2.0 licensed.

## Layout

| Path | What it is | Submitted to the marketplace |
| --- | --- | --- |
| `temenara/` | The plugin: skills, agents, config, README, licence | Yes, this folder only |
| `.claude-plugin/marketplace.json` | Marketplace entry pointing at `temenara/` | Used for marketplace install |
| `docs/` | Project notes, validation report, handoffs | No |
| `dev-tools/` | Developer-only tooling and private reference data | No |
| `assets/` | Brand images used for listings | No |
| `.github/` | Repository workflows | No |

Plugin documentation for users lives in [temenara/README.md](temenara/README.md). Security reports: [temenara/SECURITY.md](temenara/SECURITY.md).

Keep developer files, `CLAUDE.md` and `docs/` outside `temenara/`. Nothing in this repository should hold client data, real credentials or details of a real practice.
