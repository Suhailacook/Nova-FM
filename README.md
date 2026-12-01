# Nova FM

An autonomous, internet-first AI radio station.

## Goal
Build a reliable, self-hostable continuous internet radio stream using free and open-source components, then add AI-assisted programming and station management.

## Principles
- Local-first and zero-cost by default. A computer-hosted stream is available only while the host, power, and network remain online.
- Broadcast reliability before autonomy: validated fallback audio must keep playing if AI services fail.
- Traceable content: retain source references, asset metadata, scheduling decisions, and operational logs.
- Rights-aware media: broadcast only audio the station owns or is authorized to use.
- Incremental development: tests, documented setup, and reversible changes.

## Planned architecture
| Component | Responsibility |
|---|---|
| Liquidsoap | Continuous playout, queue handling, transitions, fallback |
| Icecast | Live audio streaming server |
| FFmpeg | Audio inspection, conversion, and preparation |
| Python | Station API, scheduling, health checks, AI orchestration |
| SQLite (local MVP) | Initial local metadata and job storage |
| Local TTS adapter | Generate voice tracks without a paid speech API |
| Web listener | Listen and view now-playing and schedule |

The implementation will confirm exact versions and deployment details as milestones are built. No paid service is required for the local MVP.

## Milestones
1. Repository foundation, configuration, tests, and architecture decisions.
2. Continuous Icecast + Liquidsoap broadcast with a real queue and fallback playlist.
3. Station API and dashboard integration.
4. AI Station Manager that prepares content ahead of airtime and cannot interrupt the live broadcast when unavailable.
5. Programming workflows with source attribution, freshness checks, and editorial safeguards.
6. Recovery, monitoring, external listener testing, and deployment documentation.

## Operational safeguards
- Generated news must pass source and freshness checks before broadcast.
- Do not broadcast unlicensed music or third-party audio without permission.
- Keep secrets out of Git; use environment variables and a local `.env` file.
- Report only observed stream status; never invent uptime or listener counts.

## Status
Milestone 0: repository foundation.