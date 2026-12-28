# Release Evidence Concierge

A small personal, deterministic QA agent by LuxeDigitalNest. It collects read-only public repository evidence through a Fly.io Sprites connector and recommends a concrete next check without falsely claiming release readiness.

## What the agent does

- Reads one explicitly allowlisted public repository, `luxedigitalnest/bittensor-observer`.
- Samples open issues and pull requests and identifies the latest available default-branch workflow.
- Distinguishes missing, pending, failed and successful workflow evidence. A successful workflow alone never establishes test coverage or release readiness.
- Produces a short recommendation and a dated JSON report. No write operations, private repositories, or raw GitHub credentials in the application.

## Live evidence

On December 28, 2026, the agent ran on a Fly.io Sprite with a custom API connector restricted to public-only GitHub access. Both live runs retrieved actual public data. The second run is captured in `live-sprite-output.txt`, `live-evidence.json` and `live-decision.json`. The HTML demo is a recorded snapshot; the live collection command below refreshes evidence. [Watch the 50-second narrated demo](release-evidence-demo-narrated.mp4). The narrated demo uses local synthetic speech and recorded real execution evidence. [Public Sprite demo](https://ldn-release-evidence-caqmv.sprites.app/) (limited welcome credit, may stop after expiry); [static evidence mirror](https://luxedigitalnest.github.io/ldn-release-evidence-concierge/) is intended as a persistent fallback. Results are not a guarantee of application or release quality. No generative model was used for the recommendation logic.

## Reproduce locally

```sh
python -m unittest -v
python agent.py
python server.py
```

Open `http://localhost:8080/` for the dated snapshot. The server serves only the demo HTML and rejects access to other files. The ten tests verify evidence decisions, exact allowlisted connector paths, public-only guards and HTTP behavior; the browser display was also tested in Chrome at desktop and mobile widths without external requests.

## Reproduce on a Sprite

Create a separate, least-privilege GitHub connector named `github-release-evidence` using the intended public repository scope; configure it through Fly's official management UI. Do not copy raw credentials into source or the Sprite. Authorize only the designated Sprite. Set a spend limit before running anything. On the Sprite, place `connector.py`, `evidence.py`, and `agent.py` in one directory and run:

```sh
python3 connector.py luxedigitalnest/bittensor-observer > live-evidence.json
python3 agent.py
```

The current prototype is restricted to that one public repository. The official gateway is documented at https://docs.fly.io/sprites/sprites-2/connectors. The demo server is separate and serves only a dated public snapshot. No authentication bypass or production transactions.

## License

MIT, copyright 2026 LuxeDigitalNest. Independent project; not affiliated with Fly.io or GitHub.
