import { Router } from 'express';
import { ensureRedis } from '../redis';
const r = Router();

r.get('/:jobId', async (req, res) => {
  const { jobId } = req.params;
  const redis = await ensureRedis();
  const key = `avatar:job:${jobId}`;
  const exists = await redis.exists(key);
  if (!exists) return res.status(404).json({ error: 'unknown jobId' });
  const data = await redis.hGetAll(key);
  res.json({ jobId, ...data });
});

export default r;
