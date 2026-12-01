# Nova FM Roadmap

## Milestone 0 — foundation (current)

- [x] Establish repository and project principles.
- [x] Add Python API package and environment configuration.
- [x] Add read-only Icecast status inspection.
- [x] Add initial unit tests for status payload parsing.
- [ ] Run CI and verify the service locally.

## Milestone 1 — continuous local broadcast

- Install and document Icecast, Liquidsoap, and FFmpeg for the supported host OS.
- Add a validated media-library layout and sample playlist manifest.
- Implement Liquidsoap playout with scheduled queue, approved playlist, and emergency fallback.
- Configure Icecast source credentials through environment variables.
- Expose the real mount status through the station API.
- Verify continuous playback and reconnect behavior on the local computer.

**Acceptance:** an external listener can connect to the configured mount, and the stream continues using approved fallback audio when the scheduled queue is empty.

## Milestone 2 — operational controls

- Add authenticated queue and asset-management endpoints.
- Add now-playing metadata and recent-play history.
- Add operational event logs and clear error states.
- Add a minimal responsive station dashboard.

## Milestone 3 — AI production

- Generate programme outlines and scripts as drafts.
- Track source URLs, publication times, and validation status for factual segments.
- Generate voice tracks using a local speech engine where practical.
- Validate audio duration, format, loudness, and file integrity before scheduling.

## Milestone 4 — autonomous station management

- Plan programming against the station schedule.
- Replenish the future queue before it runs low.
- Require explicit approval for new media sources and any content category with rights or editorial uncertainty.
- Keep the broadcast engine independent from AI availability.

## Milestone 5 — reliability and launch

- Add restart/recovery instructions and health monitoring.
- Test on a second device and an external network.
- Document upload bandwidth, power, firewall, and host sleep requirements.
- Evaluate hosting only if local operation is insufficient.

## Release rule

Do not call a milestone complete until its acceptance checks have been run and their results recorded. A successful GitHub commit is not proof that the radio stream works.
