# Hermes Toolkit

This Hermes profile bundles Ponytail, Design Taste Frontend, Technical Council, Prompt Master, DOCX, Playwright, Emil Design Engineering, Unslop, and Brag. The profile's `SOUL.md` defines when to use each skill and how to batch independent tool calls.

## Install and update

Use a current Hermes release with `hermes profile install`. From the root of a local copy, run:

```sh
hermes profile install .
```

On the receiving machine, install and set up the profile from GitHub:

```sh
hermes profile install https://github.com/Sundarsk-Dev/HERMES-SETUP-RADUS.git
hermes -p hermes-toolkit setup
```

To install later updates:

```sh
hermes profile update hermes-toolkit
```

The repository is public. Use `--name <name>` at install time for another profile name. Configure the model and its credentials in the receiving Hermes profile. [Hermes profile distributions](https://hermes-agent.nousresearch.com/docs/user-guide/profile-distributions)

## Install the runtimes you use

For browser work, install Node.js 22 or newer and the Playwright CLI. Install Chromium through the CLI:

```sh
npm install -g @playwright/cli
playwright-cli install-browser chromium
playwright-cli open https://example.com --browser=chromium
playwright-cli snapshot
playwright-cli close
```

For the Design Taste Frontend inspector, use a system Chrome, Edge, or Chromium executable. Set `CHROME_PATH` to its executable if discovery fails. Unslop's optional screenshot and video scripts have their own Playwright and, for video, ffmpeg requirements. [Playwright CLI](https://github.com/microsoft/playwright-cli)

For editable Word files, run `python -m pip install python-docx` in the Python environment Hermes uses for document work. Add LibreOffice if you need to render pages for layout inspection. [python-docx](https://python-docx.readthedocs.io/)

## Add selected MCP connections

Browser work in this release uses the Playwright CLI. To ship an MCP connection in a later revision, add it under `mcp_servers` in the distribution's `config.yaml` and refer to credentials as `${ENV_VAR}`. On a receiving profile that already has `config.yaml`, merge any new server entries into the profile's own config after updating. Hermes preserves the existing config by default.

Enable `supports_parallel_tool_calls` only for compatible servers with calls that can safely overlap. Hermes documents additional transport and callback requirements for calls to overlap on the same server. Verify overlap and dependency order on the receiving machine once the server is configured. [Hermes MCP](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp#parallel-tool-calls)

## Run parallel terminal checks

The command runner ships with the profile and requires Python 3.9+ on a terminal that can read the profile directory. It retains independent results, blocks dependents of failed jobs, and runs checks that declare the same resource one at a time. Use it for authorized terminal reads and checks. Hermes schedules native and MCP tool calls.

Create a plan with the target project directory as `root`. Each entry needs `id`, `kind` (`read` or `check`), `parallel_safe: true`, and `argv`. Use `after` for prerequisite job IDs and `resources` for shared state such as a build cache.

```json
{
  "root": "/absolute/path/to/project",
  "jobs": [
    {"id": "files", "kind": "read", "parallel_safe": true, "argv": ["git", "ls-files"]},
    {"id": "branch", "kind": "read", "parallel_safe": true, "argv": ["git", "branch", "--show-current"]}
  ]
}
```

From the installed profile directory, run `python tooling/workflow.py batch <plan.json> --report <scratch/result.json>`. Inspect the report for complete output. Keep plans and reports in local scratch storage.

## Skill sources

The skill directories retain their available licenses, notices, and source records. Source records describe the original packages. This distribution omits Codex-specific `agents/` metadata and Brag's legacy installer and example config. Playwright paths, DOCX runtime guidance, Technical Council dispatch instructions, and Brag's host-specific Git guidance were adapted for Hermes.
