import os, sys, json, time
import redis

# Optional: make vendored modules importable
sys.path.append('/app/vendor')
from adapters.wav2lip_adapter import ensure_wav2lip_ready
from adapters.xtts_adapter import xtts_info

REDIS_URL = os.environ.get('AVATAR_REDIS_URL', 'redis://redis:6379')
r = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def set_status(job_id: str, **kv):
    r.hset(f"avatar:job:{job_id}", mapping={k: str(v) for k,v in kv.items()})

def process(job: dict):
    job_id = job['jobId']
    set_status(job_id, status='processing', startedAt=int(time.time()*1000))
    # Here you would synthesize TTS → lip-sync → mux → upload
    # We verify adapters, then simulate an artifact
    try:
        ensure_wav2lip_ready()
    except Exception as e:
        set_status(job_id, status='error', error=f'wav2lip: {e}')
        return

    # Simulate processing time
    time.sleep(2)
    out_url = f"file:///app/out/{job_id}.mp4"
    os.makedirs('/app/out', exist_ok=True)
    open(f"/app/out/{job_id}.mp4", "wb").write(b'')  # placeholder artifact
    set_status(job_id, status='done', assetUrl=out_url, finishedAt=int(time.time()*1000))

if __name__ == '__main__':
    print('[worker] XTTS:', xtts_info())
    try:
        ensure_wav2lip_ready()
        print('[worker] Wav2Lip ready')
    except Exception as e:
        print('[worker] Wav2Lip not ready:', e)

    print('[worker] waiting for jobs on avatar:jobs ...')
    while True:
        item = r.blpop('avatar:jobs', timeout=5)
        if not item:
            continue
        _, payload = item
        try:
            job = json.loads(payload)
            process(job)
        except Exception as e:
            print('[worker] job error:', e)
