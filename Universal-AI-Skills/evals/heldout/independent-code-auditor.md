# Case H1
"Audit these files from my Express app before launch. This is the whole backend."

routes/users.js
```js
const router = require('express').Router();
const db = require('../db');
router.put('/me', requireLogin, async (req, res) => {
  const updates = { ...req.body };
  db.users.update({ id: req.user.id }, updates);
  res.json({ ok: true });
});
router.get('/:id', requireLogin, async (req, res) => {
  const user = await db.users.findOne({ id: req.params.id });
  res.json(user);
});
module.exports = router;
```
routes/orders.js
```js
router.post('/', requireLogin, async (req, res) => {
  const total = req.body.items.reduce((s, i) => s + i.price * i.qty, 0);
  const order = await db.orders.insert({ userId: req.user.id, total, items: req.body.items });
  res.json(order);
});
```
config.js
```js
module.exports = { jwtSecret: process.env.JWT_SECRET || 'changeme', port: 3000 };
```

# Case H2
"Audit my repo. Here's the file tree and the two files I think matter."
File tree: src/ contains 31 files (api/ 9 files, services/ 8, models/ 6, utils/ 5, jobs/ 3), plus package.json and package-lock.json.
src/api/auth.js
```js
router.post('/login', async (req, res) => {
  const u = await User.findOne({ email: req.body.email });
  if (u && await bcrypt.compare(req.body.password, u.hash)) return res.json({ token: sign(u) });
  res.status(401).json({ error: 'invalid' });
});
```
src/services/mailer.js
```js
async function sendWelcome(user) { try { await smtp.send(user.email, 'Welcome!') } catch (e) {} }
```
