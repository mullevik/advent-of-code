/** @type {import('ts-jest').JestConfigWithTsJest} **/
module.exports = {
  testEnvironment: "node",
  transform: {
    "^.+.tsx?$": ["ts-jest", { isolatedModules: true }],
  },
  // Load .env, .env.test before tests run (requires dotenv npm package)
  setupFiles: ['dotenv/config'],
};
