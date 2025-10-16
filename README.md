# AutoLore Avatar Engine (AAE) – Phase 2 Model Activation Build (v2.1)

This package upgrades Phase 1 (v2.0) to enable **real model inference** while preserving IP separation.
Drop the contents of `overlay/` into your Phase 1 repo root and rebuild.

**What’s included**
- GPU Dockerfile for the worker with CUDA + PyTorch.
- Canonical adapters for **Wav2Lip** (lip-sync) and **XTTS v2** (voice).
- Scripts to **place and verify** model weights (no weights are included).
- Telemetry and configuration additions.

**What’s NOT included**
- Model weights and cloud keys (you own/attach them separately).

## Quick Apply
```bash
# From the Phase 1 repo root (unzipped):
unzip AAE_v2.1_Model_Activation.zip
rsync -av overlay/ ./

# Build containers
docker compose build worker

# (Optional) Place weights, then verify:
bash scripts/fetch_models.sh   # (if you provide URLs via env)
python scripts/verify_models.py
```

## Weight Locations (required after you acquire them)
- Wav2Lip generator weights → `worker/weights/wav2lip/Wav2Lip.pth`
- XTTS v2 (or other TTS) weights → `worker/weights/xtts/` (engine-specific files)

Run `python scripts/verify_models.py` to confirm SHA-256 and readiness.


# AAIR Avatar Overlay

Avatar API service with Express, TypeScript, Redis, and WebSocket support.

## 🚀 Live Deployment

**Production API**: https://aair-avatar-api.onrender.com

## 📡 API Endpoints

### Health Check
```
GET /healthz
```
Returns service and Redis health status.

### Sessions
```
POST /v1/avatar/sessions
Content-Type: application/json

{
  "userId": "string",
  "metadata": {}
}
```

### Speak Jobs
```
POST /v1/avatar/speak
Content-Type: application/json

{
  "sessionId": "string",
  "text": "string",
  "voice": "string"
}
```

### Job Status
```
GET /v1/avatar/jobs/:jobId
```

### JWKS
```
GET /.well-known/jwks.json
```

### WebSocket Events
```
WS /v1/avatar/events
```

## 🛠️ Local Development

### Prerequisites
- Node.js 20.12.2+
- pnpm 8.15.0+
- Docker (for Redis)
- Python 3.8+ (for key generation)

### Setup

1. **Install dependencies:**
```bash
pnpm install
```

2. **Start Redis:**
```bash
docker run -d -p 6379:6379 --name avatar-redis redis:alpine
```

3. **Generate JWKS keys:**
```bash
cd scripts
pip install cryptography
python gen_jwks.py
```

4. **Create `.env` file:**
```bash
cp .env.example .env
```

5. **Update `.env` with generated keys:**
- Copy contents from `scripts/avatar_private_key.pem` to `AVATAR_JWKS_PRIVATE_KEY`
- Copy contents from `scripts/avatar_jwks.json` to `AVATAR_JWKS_PUBLIC_JSON`

6. **Start development server:**
```bash
cd packages/avatar-api
pnpm run dev
```

7. **Test locally:**
```bash
curl http://localhost:8080/healthz
```

## 📦 Project Structure

```
aair-avatar-overlay/
├── packages/
│   ├── avatar-api/          # Main API service (DEPLOY THIS)
│   │   ├── src/
│   │   │   ├── index.ts     # Entry point
│   │   │   ├── redis.ts     # Redis client
│   │   │   └── routes/
│   │   │       ├── sessions.ts
│   │   │       ├── speak.ts
│   │   │       ├── jobs.ts
│   │   │       └── jwks.ts
│   │   ├── package.json
│   │   └── tsconfig.json
│   ├── avatar-sdk/          # Client SDK (library)
│   ├── avatar-worker/       # Background worker (future)
│   └── shared/              # Shared types
├── infra/
│   └── render.yaml          # Render deployment config
├── scripts/
│   └── gen_jwks.py         # Key generator
├── .env.example            # Environment template
├── .gitignore              # Git ignore rules
├── package.json            # Root package.json
├── pnpm-workspace.yaml     # Workspace config
└── README.md              # This file
```

## 🔐 Environment Variables

See `.env.example` for all required variables.

**Required for deployment:**
- `AVATAR_REDIS_URL` - Redis connection string
- `AVATAR_JWKS_PRIVATE_KEY` - RSA private key (PEM format)
- `AVATAR_JWKS_PUBLIC_JSON` - Public JWKS JSON
- `AVATAR_ALLOWED_ORIGINS` - CORS origins (comma-separated)

## 📝 Tech Stack

- **Runtime**: Node.js 20.12.2
- **Framework**: Express + TypeScript
- **Database**: Redis 7.x
- **WebSocket**: ws
- **Auth**: JWKS (RS256)
- **Package Manager**: pnpm
- **Deployment**: Render Blueprint

## 🚢 Deployment

Deployed automatically via Render Blueprint on push to `main` branch.

See `infra/render.yaml` for deployment configuration.

## 📄 License

Private - All rights reserved