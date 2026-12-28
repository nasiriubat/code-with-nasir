import { createServer } from "node:http";
import { Worker } from "node:worker_threads";

const server = createServer((req, res) => {
  if (req.url === "/report") {
    const helper = new Worker("./report.js");
    helper.on("exit", () => res.end("Done"));
    return;
  }
  res.end("Done");
});

server.listen(3000);
