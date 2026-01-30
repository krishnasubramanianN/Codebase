const express = require('express');
const os = require('os');
const app = express();

app.get('/', (req, res) => {
  res.send(`
    <h1>DevOps Load Balanced App</h1>
    <p>Served from: ${os.hostname()}</p>
  `);
});

app.listen(3000, () => {
  console.log('App running on port 3000');
});