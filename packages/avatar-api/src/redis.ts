import { createClient } from 'redis';

const url = process.env.AVATAR_REDIS_URL || 'redis://localhost:6379';
export const redis = createClient({ url });

export async function ensureRedis() {
  if (!redis.isOpen) {
    await redis.connect();
  }
  return redis;
}
