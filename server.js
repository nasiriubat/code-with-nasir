import { createServer } from "node:http";
import { readFileSync, writeFileSync } from "node:fs";

const server = createServer((req, res) => {
  if (req.url !== "/") return res.end();
  const visits = Number(readFileSync("visits.txt")) + 1;
  writeFileSync("visits.txt", String(visits));
  res.end("You are visitor " + visits);
});

server.listen(3000);
console.log("Open http://localhost:3000");
