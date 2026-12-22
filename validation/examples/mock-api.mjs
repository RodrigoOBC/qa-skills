import { createServer } from 'node:http';
import { randomUUID } from 'node:crypto';

const users = new Map();
const server = createServer(async (req, res) => {
  const reply = (status, body) => {
    res.writeHead(status, { 'content-type': 'application/json' });
    res.end(body === undefined ? undefined : JSON.stringify(body));
  };
  if (req.url === '/health') return reply(200, { ok: true });
  if (req.headers.authorization !== 'Bearer example-only') return reply(401);
  if (req.method === 'POST' && req.url === '/users') {
    const chunks = [];
    for await (const chunk of req) chunks.push(chunk);
    let body;
    try { body = JSON.parse(Buffer.concat(chunks).toString()); }
    catch { return reply(400); }
    if (!body.name) return reply(400);
    const user = { ...body, id: randomUUID() };
    users.set(user.id, user);
    return reply(201, user);
  }
  const match = /^\/users\/([^/]+)$/.exec(req.url);
  if (match && req.method === 'DELETE') return reply(users.delete(match[1]) ? 204 : 404);
  if (match && req.method === 'GET') return users.has(match[1]) ? reply(200, users.get(match[1])) : reply(404);
  return reply(404);
});
server.listen(4173, '127.0.0.1');
