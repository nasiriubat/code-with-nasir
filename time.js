// One possible answer to "add a page called time"
import { createServer } from "node:http";

const server = createServer((req, res) => {
  if (req.url === "/time") return res.end(new Date().toLocaleTimeString());
  res.end("Try /time");
});

server.listen(3000);
