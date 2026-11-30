#!/usr/bin/env node

import { runBot } from "./run";
import { loadSecretsFromLocal } from "./base";
import * as dotenv from 'dotenv';

// Load environment variables from secrets.env
dotenv.config({ path: "secrets.env" });

try {
  const secret = loadSecretsFromLocal();

  console.log(`Running bot with dryRun=true`);
  runBot(secret, true); // Always run in dry-run mode for safety during testing
} catch (e) {
  const err = e as Error;
  if (err.message.includes('Undefined required env variable')) {
    console.error("No secrets.env found or missing required environment variables.");
    console.log("Create 'secrets.env' with your credentials. See bot/README.md for setup.");
    process.exit(1);
  }
  throw err;
}
