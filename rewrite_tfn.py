#!/usr/bin/env python3
"""Rewrite tfn.py with cloud command integration."""

import re

with open('scripts/tfn.py', 'r') as f:
    content = f.read()

# 1. Fix the cmd_map to include cloud
# The cmd_map is defined in main(), after build_parser() return
# Insert cloud after armory in cmd_map
content = content.replace(
    '''    "armory": cmd_armory,
    }''',
    '''    "armory": cmd_armory,
    "cloud": cmd_cloud,
    }'''
)

# 2. Add cloud subparser in build_parser, after armory parser
# Find the armory parser section and add cloud after it
old_armory_parser = '''    # armory\n    p_armory = subparsers.add_parser(\"armory\", help=\"Armory catalog\")\n    p_armory.add_argument(\"subcmd\", help=\"Subcommand (list, search, info, sync)\")\n    p_armory.add_argument(\"args\", nargs=argparse.REMAINDER, help=\"Additional arguments\")\n\n    return parser'''

new_armory_parser = '''    # armory\n    p_armory = subparsers.add_parser(\"armory\", help=\"Armory catalog\")\n    p_armory.add_argument(\"subcmd\", help=\"Subcommand (list, search, info, sync)\")\n    p_armory.add_argument(\"args\", nargs=argparse.REMAINDER, help=\"Additional arguments\")\n\n    # cloud\n    p_cloud = subparsers.add_parser(\"cloud\", help=\"Cloud mode management (OAuth, status, logout)\")\n    p_cloud.add_argument(\"subcmd\", choices=[\"login\", \"status\", \"logout\"], help=\"Cloud subcommand\")\n\n    return parser'''

content = content.replace(old_armory_parser, new_armory_parser)

# 3. Add the cmd_cloud function implementation at the end (before __name__ block)
# Find the position before "if __name__"
cloud_func = '''\ndef cmd_cloud(args: argparse.Namespace) -> int:\n    \"\"\"Cloud mode management (OAuth, status, logout).\"\"\"\n    command = args.cloud_subcmd\n    if command == \"login\":\n        # TODO: Implement GitHub OAuth device code flow\n        # - Generate device code from GitHub API\n        # - User visits URL and enters code\n        # - Poll for token exchange\n        # - Store encrypted token in ~/.config/tfn/cloud.json\n        print(\"[tfn] Cloud login - OAuth device code flow pending implementation\")\n        return 0\n    elif command == \"status\":\n        token_path = Path.home() / \".config\" / \"tfn\" / \"cloud.json\"\n        if token_path.exists():\n            import json\n            token_data = json.loads(token_path.read_text())\n            print(f\"[tfn] Cloud mode: ENABLED (org: {token_data.get('org', 'unknown')})\")\n            print(f\"[tfn] Connected repo: {token_data.get('repo', 'unknown')}\")\n        else:\n            print(\"[tfn] Cloud mode: DISABLED (no token found)\")\n            print(\"[tfn] Run 'tfn cloud login' to enable cloud mode\")\n        return 0\n    elif command == \"logout\":\n        token_path = Path.home() / \".config\" / \"tfn\" / \"cloud.json\"\n        if token_path.exists():\n            token_path.unlink()\n            print(\"[tfn] Cloud mode disabled. Token cleared.\")\n        else:\n            print(\"[tfn] No cloud token to clear.\")\n        return 0\n    err(f\"Unknown cloud subcommand: {args.cloud_subcmd}\")\n    return 1'''

# Insert before the "if __name__ == \"__main__\"" line
insert_pos = content.find('if __name__ == "__main__"')
if insert_pos == -1:
    print("ERROR: Could not find insertion point for cloud func")
    sys.exit(1)

content = content[:insert_pos] + cloud_func + content[insert_pos:]

# Write the modified content
with open('scripts/tfn.py', 'w') as f:
    f.write(content)

print("tfn.py rewritten successfully with cloud commands")
