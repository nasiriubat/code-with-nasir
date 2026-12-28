import { createServer } from "node:http";
import { setTimeout } from "node:timers/promises";

const server = createServer(async (req, res) => {
  if (req.url === "/report") await setTimeout(5000);
  res.end("Done");
});

server.listen(3000);
