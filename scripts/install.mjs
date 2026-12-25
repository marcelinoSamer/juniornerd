#!/usr/bin/env node
// Runs the two Claude Code commands that install Shipwright from GitHub.
import { spawnSync } from "node:child_process";

const commands = [
  "claude plugin marketplace add marcelinoSamer/shipwright",
  "claude plugin install shipwright@shipwright",
];

for (const command of commands) {
  console.log(`> ${command}`);
  const { status } = spawnSync(command, { stdio: "inherit", shell: true });
  if (status !== 0) {
    console.error("\nInstall stopped. Shipwright needs Claude Code: https://code.claude.com/docs");
    console.error("For other agents, run: npx skills add marcelinoSamer/shipwright");
    process.exit(1);
  }
}
console.log("\nDone. Start Claude Code and try: /shipwright:engineer <your task>");
