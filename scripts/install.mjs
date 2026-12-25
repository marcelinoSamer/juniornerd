#!/usr/bin/env node
// Runs the two Claude Code commands that install Junior Nerd from GitHub.
import { spawnSync } from "node:child_process";

const commands = [
  "claude plugin marketplace add marcelinoSamer/juniornerd",
  "claude plugin install juniornerd@juniornerd",
];

for (const command of commands) {
  console.log(`> ${command}`);
  const { status } = spawnSync(command, { stdio: "inherit", shell: true });
  if (status !== 0) {
    console.error("\nInstall stopped. Junior Nerd needs Claude Code: https://code.claude.com/docs");
    console.error("For other agents, run: npx skills add marcelinoSamer/juniornerd");
    process.exit(1);
  }
}
console.log("\nDone. Start Claude Code and try: /juniornerd:engineer <your task>");
