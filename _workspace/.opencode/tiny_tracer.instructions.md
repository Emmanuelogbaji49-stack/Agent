---
description: "Use when: API tracing, binary analysis, tracing API calls, tiny_tracer"
applyTo: '**/*.{exe,dll,bin,pdb,sys}'
---
# tiny_tracer — API Tracer

Shared API tracing tool ([tiny_tracer](https://github.com/hasherezade/tiny_tracer)) for binary analysis.

## Location & Usage
- **Path:** `C:\Users\USER\AppData\Roaming\Code\User\toolbox\tiny-tracer`
- **Run:** `python run_tiny_tracer.py <target_exe> [args]` or `./run_tiny_tracer.ps1 <target_exe> [args]`
- Uses `tiny_tracer32.exe` (edit script for 64-bit)
- See `TINY_TRACER_README.md` in TOOLBOX for advanced usage

## Agent Rules
- NEVER copy tiny_tracer into project workspaces — always use the shared TOOLBOX path
- Invoke helper scripts automatically when API tracing is needed
- Call with the full path to the target executable from any workspace
