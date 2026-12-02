import os
import sys

prefix = sys.argv[1] if len(sys.argv) > 1 else "/tmp/tfn-termux-test"
repo_root = "/home/chato/chato-desk/second-brain/task-force-null"

wrapper = f"""#!/usr/bin/env bash
# Termux wrapper for tfn CLI
export TFN_HOME="{prefix}/.tfn"
export TFN_CONFIG="{prefix}/etc/tfn/cloud.json"

# Ensure config directory exists
mkdir -p "$TFN_HOME"

# Execute the main tfn script with Python
exec python3 "{repo_root}/scripts/tfn.py" "$@"
"""

wrapper_path = f"{prefix}/bin/tfn"
with open(wrapper_path, "w") as f:
    f.write(wrapper)

os.chmod(wrapper_path, 0o755)
print(f"Wrapper written to {wrapper_path}")
