import { Router } from 'express';
import { randomUUID } from 'crypto';

const r = Router();
r.post('/', (req, res) => {
  const sessionId = randomUUID();
  const receiptId = `rcpt_${Date.now()}`;
  res.json({ sessionId, receiptId });
});
export default r;
