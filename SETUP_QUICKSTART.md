1) Copy `.env.example` → `.env` and fill secrets.
2) Put weights:
   - `packages/avatar-worker/weights/wav2lip/Wav2Lip.pth`
   - `packages/avatar-worker/weights/xtts/*`
3) Local run: `docker compose up --build` (GPU required for worker).
4) Render: import `infra/render.yaml`, enable WebSockets on API.
5) AAIR: set env vars and use `@arc/aair-avatar-sdk`.
