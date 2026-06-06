"""
Python helper to run tiny_tracer from TOOLBOX
Usage:
    python run_tiny_tracer.py <target_exe> [args]
"""
import os
import sys
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_tiny_tracer.py <target_exe> [args]")
        sys.exit(1)
    toolbox_dir = os.path.dirname(os.path.abspath(__file__))
    tracer_dir = os.path.join(toolbox_dir, "tiny_tracer")
    tracer_exe = os.path.join(tracer_dir, "tiny_tracer32.exe")  # Edit for 64-bit if needed
    if not os.path.exists(tracer_exe):
        print(f"tiny_tracer executable not found: {tracer_exe}")
        sys.exit(1)
    args = [tracer_exe] + sys.argv[1:]
    subprocess.run(args)

if __name__ == "__main__":
    main()
