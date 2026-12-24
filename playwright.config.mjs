// The demo's own tests. This project's ports are 9350 to 9374 and every server names one: 9351, or ASANOVA_TEST_PORT for a worktree.
import process from "node:process";
import { defineConfig, devices } from "@playwright/test";

const port = Number(process.env.ASANOVA_TEST_PORT ?? 9351);
if (!Number.isInteger(port) || port < 9350 || port > 9374) throw new Error("ASANOVA_TEST_PORT is a port from 9350 to 9374.");

export default defineConfig({
  testDir: "e2e",
  testMatch: "*.demo.mjs",
  fullyParallel: true,
  workers: 2,
  forbidOnly: true,
  reporter: "list",
  use: { baseURL: `http://127.0.0.1:${port}` },
  webServer: { command: `node scripts/serve.mjs ${port}`, url: `http://127.0.0.1:${port}/`, reuseExistingServer: false, timeout: 30000 },
  projects: [
    { name: "chromium-desk", use: { ...devices["Desktop Chrome"], viewport: { width: 1440, height: 900 } } },
    { name: "chromium-phone", use: { ...devices["Desktop Chrome"], viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true } },
  ],
});
