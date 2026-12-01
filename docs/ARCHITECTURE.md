# Nova FM Architecture

## Runtime boundaries

Nova FM separates the listener-facing application from the broadcast engine.

- **Station API:** serves liveness, operational status, and now-playing metadata.
- **Liquidsoap:** owns continuous playout, queue selection, transitions, and fallback source selection.
- **Icecast:** distributes the encoded stream to listeners.
- **FFmpeg:** inspects and prepares audio assets before they enter the broadcast library.
- **AI workers:** prepare scripts and voice tracks ahead of airtime. They do not sit in the live audio path.

An AI worker failure must never stop Liquidsoap or Icecast.

## Broadcast source priority

The intended playout priority is:

1. Scheduled, validated programme or episode.
2. Approved station playlist.
3. Approved emergency/fallback audio.

The final source must be a real, pre-validated audio asset. Do not silently substitute silence and label the station live. If no approved fallback asset exists, surface an explicit operational warning.

## Status semantics

- `live`: the configured Icecast status endpoint reports the configured mount.
- `idle`: Icecast responds, but the configured mount is not present.
- `unavailable`: the status endpoint could not be queried.
- `/healthz`: API process liveness only; it is not proof of a live radio stream.

Listener counts and current title are reported only when Icecast supplies them.

## Data and secrets

The first local milestone uses environment configuration and does not require a database. Persistent schedules, assets, approvals, and audit history will be introduced with the broadcast queue milestone.

Secrets belong in environment variables or an untracked local `.env` file. Never commit source passwords, admin passwords, API keys, or private credentials.

## Content safeguards

- News items require attributable sources and freshness checks before scheduling.
- Generated content is stored as a draft until validation passes.
- Music and third-party audio require documented broadcast permission.
- Scheduling and AI decisions should be auditable.
