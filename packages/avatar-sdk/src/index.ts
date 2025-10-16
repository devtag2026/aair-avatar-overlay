import fetch from 'node-fetch';
import WebSocket from 'ws';
export async function createSession(baseUrl: string){
  const r = await fetch(`${baseUrl}/v1/avatar/sessions`, {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({})});
  if(!r.ok) throw new Error(`createSession failed: ${r.status}`);
  return r.json();
}
export async function speak(baseUrl: string, body: any){
  const r = await fetch(`${baseUrl}/v1/avatar/speak`, {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify(body)});
  if(!r.ok) throw new Error(`speak failed: ${r.status}`);
  return r.json();
}
export function events(baseUrl: string){
  return new WebSocket(baseUrl.replace(/^http/,'ws') + '/v1/avatar/events');
}
export async function getJob(baseUrl: string, jobId: string){
  const r = await fetch(`${baseUrl}/v1/avatar/jobs/`+jobId);
  if(!r.ok) throw new Error(`getJob failed: ${r.status}`);
  return r.json();
}
