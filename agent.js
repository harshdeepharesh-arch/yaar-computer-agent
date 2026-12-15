#!/usr/bin/env node
// Yaar Computer Agent — JavaScript (Node.js) version, by Harshdeep Singh.
// Chalana: node agent.js   |   node agent.js info   |   node agent.js shell "dir"
const { execSync, spawn } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path"), readline = require("readline");
const DANGEROUS = /\b(rm\s+-rf|del\s+\/[sq]|format\s|shutdown|mkfs)\b/i;

function shell(cmd) {
  if (DANGEROUS.test(cmd)) return "Rok diya — khatarnak command, pehle socho phir chalao.";
  try { return execSync(cmd, { encoding: "utf8", timeout: 120000 }).trim() || "(koi output nahi)"; }
  catch (e) { return String(e.stdout || "") + String(e.stderr || e.message); }
}
function info() {
  return `OS: ${os.type()} ${os.release()} | CPU cores: ${os.cpus().length} | ` +
    `RAM free: ${Math.round(os.freemem()/2**30)} GB / ${Math.round(os.totalmem()/2**30)} GB | Home: ${os.homedir()}`;
}
function openApp(name) {
  const cmd = process.platform === "win32" ? `start "" "${name}"`
    : process.platform === "darwin" ? `open -a "${name}"` : `(${name} >/dev/null 2>&1 &)`;
  return shell(cmd) || `${name} khola`;
}
const TOOLS = {
  shell, info: () => info(), open: openApp,
  web: (url) => openApp(url),
  ls: (dir) => fs.readdirSync(dir || ".").sort().join("\n"),
  read: (f) => fs.readFileSync(f.replace(/^~/, os.homedir()), "utf8").slice(0, 4000),
};
function doTask(task) {
  const [head, ...rest] = task.trim().split(/\s+/);
  const tool = TOOLS[head.toLowerCase()];
  console.log(tool ? tool(rest.join(" ")) :
    "Try karo: info | shell <command> | open <app> | web <url> | ls <folder> | read <file>");
}
console.log("🤖 Yaar Computer Agent (JavaScript) —", info());
if (process.argv.length > 2) { doTask(process.argv.slice(2).join(" ")); process.exit(0); }
const rl = readline.createInterface({ input: process.stdin, output: process.stdout, prompt: "\nTask> " });
rl.prompt();
rl.on("line", (line) => {
  if (["exit", "quit", "band"].includes(line.trim().toLowerCase())) return rl.close();
  try { doTask(line); } catch (e) { console.log("Error:", e.message); }
  rl.prompt();
});
