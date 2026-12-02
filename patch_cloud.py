import sys
sys.path.insert(0, '/home/chato/chato-desk/second-brain/task-force-null/scripts')

# Read the current tfn.py
with open('scripts/tfn.py', 'r') as f:
    content = f.read()

# 1. Add cloud to the cmd_map (after armory entry)
cmd_map_insert = '''    # cloud
    cmd_map["cloud"] = cmd_cloud,'''

content = content.replace(
    '    # armory',
    cmd_map_insert
)

# 2. Add cmd_cloud function handler at the end (before the __name__ block)
cloud_cmd = '''\ndef cmd_cloud(args: argparse.Namespace) -> int:\n    \"\"\"Cloud mode management (OAuth, status, logout).\"\"\"\n    command = args.command\nn    if command == \"login\":\n        return cmd_cloud_login(args)\n    elif command == \"status\":\n        return cmd_cloud_status(args)\n    elif command == \"logout\":\n        return cmd_cloud_logout(args)\n    err(f\"Unknown cloud subcommand: {args.command}\")\n    return 1\n'''

# Find the position to insert - before the "if __name__" block
insert_pos = content.rfind('if __name__')
if insert_pos == -1:
    print("ERROR: Could not find insertion point")
    sys.exit(1)

content = content[:insert_pos] + cloud_cmd + content[insert_pos:]

# 3. Add the cloud subparser after the armory parser
# Find the armory parser section and add cloud after it
armory_parser_section = '''    # armory\n    p_armory = subparsers.add_parser(\"armory\", help=\"Armory catalog\")\n    p_armory.add_argument(\"subcmd\", help=\"Subcommand (list, search, info, sync)\")\n    p_armory.add_argument(\"args\", nargs=argparse.REMAINDER, help=\"Additional arguments\")\n\n    return parser'''

cloud_parser_section = '''    # armory\n    p_armory = subparsers.add_parser(\"armory\", help=\"Armory catalog\")\n    p_armory.add_argument(\"subcmd\", help=\"Subcommand (list, search, info, sync)\")\n    p_armory.add_argument(\"args\", nargs=argparse.REMAINDER, help=\"Additional arguments\")\n\n    # cloud\n    p_cloud = subparsers.add_parser(\"cloud\", help=\"Cloud mode management (OAuth, status, logout)\")\n    p_cloud.add_argument(\"subcmd\", choices=[\"login\", \"status\", \"logout\"], help=\"Cloud subcommand\")\n\n    return parser'''

content = content.replace(armory_parser_section, cloud_parser_section)

# Write the modified content
with open('scripts/tfn.py', 'w') as f:
    f.write(content)

print("tfn.py patched successfully for cloud commands")
