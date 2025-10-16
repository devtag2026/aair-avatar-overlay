import { Router } from 'express';
import { randomUUID } from 'crypto';
import { ensureRedis } from '../redis';

const r = Router();
r.post('/', async (req, res) => {
  const { sessionId, text, voiceId, style, receiptId } = req.body || {};
  if (!sessionId || !text) return res.status(400).json({ error: 'sessionId and text required' });

  const jobId = `job_${Date.now()}_${randomUUID()}`;
  const job = { jobId, sessionId, text, voiceId: voiceId || 'default', style: style || 'neutral', receiptId: receiptId || null, createdAt: Date.now() };

  const redis = await ensureRedis();
  await redis.hSet(`avatar:job:${jobId}`, { status: 'queued', createdAt: job.createdAt.toString() });
  await redis.rPush('avatar:jobs', JSON.stringify(job));

  res.json({ jobId });
});
export default r;
