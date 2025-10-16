import { Router } from 'express';
const r = Router();
r.get('/jwks.json', (_req, res) => {
  const jwks = process.env.AVATAR_JWKS_PUBLIC_JSON;
  if (!jwks) return res.status(404).json({ error: 'JWKS not configured' });
  try {
    const parsed = JSON.parse(jwks);
    return res.json(parsed);
  } catch {
    return res.status(500).json({ error: 'Invalid JWKS JSON' });
  }
});
export default r;
