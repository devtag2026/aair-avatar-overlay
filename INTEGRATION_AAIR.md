# AAIR Integration (Minimal)

Add `.env` in AAIR:
- `AAIR_OVERLAY_AVATAR=enabled`
- `AVATAR_API_BASE_URL=https://avatar-api.example.com`
- `AVATAR_JWKS_URL=https://avatar-api.example.com/.well-known/jwks.json`
- `AVATAR_ALLOWED_ORIGINS=<AAIR web urls>`

Use the SDK:
```ts
import { createSession, speak, events } from '@arc/aair-avatar-sdk';
const base = process.env.AVATAR_API_BASE_URL!;
const { sessionId } = await createSession(base);
const { jobId } = await speak(base, { sessionId, text: "Hello from AAIR" });
const ws = events(base); // listen for viseme/playback events
```
