# GPU Runner Setup — Entertainment

## Current integration status

The `AI GPU Orchestrator` workflow can route a render to either:

- `cpu`: GitHub-hosted Ubuntu runner (available without a GPU account).
- `gpu`: a Linux x64 self-hosted GitHub Actions runner carrying the labels
  `self-hosted`, `linux`, `x64`, and `gpu`.

**Important:** this first stage does not rent, create, or shut down cloud GPUs.
The GPU job only starts when a matching runner is already online. This avoids
unexpected cloud charges and prevents a workflow from creating paid resources.

## Runner requirements

- Linux x86_64.
- NVIDIA GPU with a working host driver.
- `nvidia-smi` available in the runner environment.
- Blender and FFmpeg installed and available on `PATH`.
- GitHub Actions runner registered with all four labels above.

## Run it

1. Open **Settings → Actions → Runners** in this repository.
2. Add a Linux x64 self-hosted runner on a GPU machine you are authorized to use.
3. Ensure its labels include `gpu`.
4. Open **Actions → AI GPU Orchestrator → Run workflow**.
5. Select `gpu` and confirm that the machine is already provisioned and any costs are approved.

If no matching GPU runner is online, the GPU job remains queued. Choose `cpu`
to use GitHub-hosted compute instead.

## Planned provider automation

The next stage can connect a cloud GPU provider (for example, RunPod) using its
official API to provision a temporary runner, register it with GitHub, execute
the render, upload artifacts, and tear the machine down in an unconditional
cleanup step.

That stage requires a provider account, API credentials stored only as GitHub
Actions Secrets, and explicit approval of the provider's pricing and spending
limits. Never commit API keys, runner registration tokens, or billing details.
