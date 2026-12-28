import { createServer } from "node:http";

function work() {
  const end = Date.now() + 5000;
  while (Date.now() < end) {}
}

const server = createServer((req, res) => {
  if (req.url === "/report") work();
  res.end("Done");
});

server.listen(3000);
