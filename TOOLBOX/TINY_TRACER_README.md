# tiny_tracer Integration (TOOLBOX)

## Location
- TOOLBOX path: `C:\Users\USER\AppData\Roaming\Code\User\toolbox\tiny-tracer`
- Helper script: `run_tiny_tracer.ps1`

## Usage
1. Place your target executable and arguments as needed.
2. Run from PowerShell:
   ```powershell
   cd C:\Users\USER\AppData\Roaming\Code\User\toolbox\tiny-tracer
   .\run_tiny_tracer.ps1 <target_exe> [args]
   ```
   Example:
   ```powershell
   .\run_tiny_tracer.ps1 C:\Path\To\app.exe
   ```
3. The script will invoke `tiny_tracer32.exe` (edit for 64-bit if needed).

## For Agents
- When API tracing is required, invoke the helper script with the target binary.
- Update AGENTS.md/global instructions to reference this TOOLBOX location and usage.
