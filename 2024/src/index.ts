import * as functions from "@google-cloud/functions-framework";
import { runBot } from "./bot/run";
import { loadSecretsFromLocal } from "./bot/base";

const handler = functions.cloudEvent("aocBotEntrypoint", async (ce: any) => {
  console.log(ce.data?.message.messageId);
  const secrets = loadSecretsFromLocal();
  await runBot(secrets, false);
  console.log("Execution successful");
});
