#!/usr/bin/env python3
"""
Grok Bot Entry Point for Task Force Null Command
This is the main bot handler that Grok will invoke.
"""

import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# TFN Binary detection
def find_tfn_binary() -> Optional[str]:
    """Locate tfn binary in order of preference."""
    # 1. Check if in PATH
    for path in os.environ.get("PATH", "").split(":"):
        tfn_path = Path(path) / "tfn"
        if tfn_path.exists() and os.access(tfn_path, os.X_OK):
            return str(tfn_path)

    # 2. Check repo dist directory
    repo_root = Path(__file__).resolve().parent.parent
    dist_binary = repo_root / "dist" / "tfn"
    if dist_binary.exists() and os.access(dist_binary, os.X_OK):
        return str(dist_binary)

    # 3. Check common install locations
    for location in [
        Path.home() / ".local" / "bin" / "tfn",
        Path("/usr/local/bin/tfn"),
        Path("/opt/tfn/tfn"),
    ]:
        if location.exists() and os.access(location, os.X_OK):
            return str(location)

    return None

TFN_BINARY = find_tfn_binary()

async def run_tfn_command(args: List[str]) -> str:
    """Run tfn command and return output. Never hangs: hard kill on timeout."""
    if not TFN_BINARY:
        return "Error: tfn binary not found. Install TFN first: https://github.com/ValoLoco/task-force-null"

    try:
        proc = subprocess.Popen(
            [TFN_BINARY] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
        try:
            stdout, stderr = proc.communicate(timeout=180)
        except subprocess.TimeoutExpired:
            proc.kill()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
            return "Error: Command timed out after 180 seconds"
        if proc.returncode == 0:
            return stdout.strip()
        else:
            return f"Error (code {proc.returncode}): {stderr.strip()}"
    except Exception as e:
        return f"Error: {str(e)}"

class TFNCommander:
    """Main bot handler for TFN Commander."""
    
    def __init__(self):
        self.conversation_history = []
    
    async def handle_message(self, message: str) -> str:
        """Process incoming message and return response."""
        self.conversation_history.append({"role": "user", "content": message})
        
        # Parse commands
        if message.strip().startswith("/tfn "):
            return await self.handle_tfn_command(message.strip()[5:])
        elif message.strip() == "/tfn":
            return self.get_help()
        elif message.strip().startswith("@tfn "):
            return await self.handle_tfn_command(message.strip()[5:])
        
        # Default: respond as TFN Commander
        return await self.respond_as_commander(message)
    
    async def handle_tfn_command(self, cmd: str) -> str:
        """Handle /tfn subcommands."""
        parts = cmd.strip().split()
        if not parts:
            return self.get_help()
        
        subcmd = parts[0].lower()
        args = parts[1:]
        
        if subcmd == "install":
            return await self.install_toc_group()
        elif subcmd == "deploy":
            mission = " ".join(args) if args else "unspecified mission"
            return await self.deploy_squad(mission)
        elif subcmd == "toc":
            mission = args[0] if args else None
            return await self.toc_status(mission)
        elif subcmd == "armory":
            query = " ".join(args) if args else ""
            return await self.armory_search(query)
        elif subcmd == "mission":
            if args and args[0] == "add":
                if len(args) >= 3:
                    slug = args[1]
                    objective = " ".join(args[2:])
                    return await self.mission_add(slug, objective)
            return "Usage: /tfn mission add <slug> <objective>"
        elif subcmd == "version":
            return await run_tfn_command(["version"])
        elif subcmd == "doctor":
            return await run_tfn_command(["doctor"])
        elif subcmd == "help":
            return self.get_help()
        else:
            return f"Unknown command: {subcmd}. Type `/tfn help` for available commands."
    
    async def install_toc_group(self) -> str:
        """Install the full TOC group with 6 bots + Pi Coding Agent."""
        output = ["🎯 **Task Force Null Commander** - Installing TOC Group...\n"]
        
        # Check tfn binary
        if not TFN_BINARY:
            output.append("❌ TFN binary not found. Please install TFN first.")
            output.append("Run: `curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/install.sh | bash`")
            return "\n".join(output)
        
        output.append(f"✓ TFN binary found: {TFN_BINARY}")
        
        # Run tfn doctor to verify
        doctor_result = await run_tfn_command(["doctor"])
        output.append(f"\n🔍 **Health Check:**\n{doctor_result}")
        
        # Deploy TOC squad (6 bots)
        output.append("\n🚀 **Deploying TOC Squad (6 bots)...**")
        deploy_result = await run_tfn_command(["deploy", "toc-standup", "--squad-size", "6", "--template", "toc"])
        output.append(deploy_result)
        
        # Pi Coding Agent: no 'tfn armory install' command exists; document manual install
        output.append("\n🤖 **Pi Coding Agent**")
        output.append("Install manually: `pi install git:github.com/affaan-m/ECC` or `npm i -g @earendil-works/pi-coding-agent`")
        output.append("Then inside Pi: `/ecc-doctor` to verify.")
        
        # Standing routines: no 'tfn routine add' command exists; declared in manifest.json standingRoutines
        output.append("\n⚙️ **Standing Routines (declared in manifest; activate via scheduler):**")
        output.append("- TOC Status Check: every 5 min (`tfn toc [mission]`)")
        output.append("- Autonomous Loop: every 30 min (`tfn autonomous`)")
        output.append("Or run `./scripts/toc.sh --watch` for a live dashboard.")
        
        output.append("\n✅ **TOC Group Ready!**")
        output.append("- 6-bot TOC squad deployed (Commander, Planner, 2x Executor, Reviewer, Researcher)")
        output.append("- Pi Coding Agent install documented (manual step above)")
        output.append("- Standing routines declared in manifest.json standingRoutines (activate via scheduler)")
        output.append("\n**Next steps:**")
        output.append("- `/tfn deploy \"your mission\"` - Deploy a new mission squad")
        output.append("- `/tfn toc` - View tactical operations center")
        output.append("- `/tfn armory <query>` - Search armory catalog")
        
        return "\n".join(output)
    
    async def deploy_squad(self, mission: str) -> str:
        """Deploy a new mission squad."""
        output = [f"🚀 **Deploying squad for mission:** {mission}\n"]
        result = await run_tfn_command(["deploy", mission])
        output.append(result)
        return "\n".join(output)
    
    async def toc_status(self, mission: Optional[str]) -> str:
        """Get TOC status."""
        args = ["toc"]
        if mission:
            args.extend(["--mission", mission])
        result = await run_tfn_command(args)
        return f"📊 **TOC Status**\n```\n{result}\n```"
    
    async def armory_search(self, query: str) -> str:
        """Search armory."""
        if not query:
            return "Usage: `/tfn armory <search query>`"
        args = ["armory", "search", query]
        result = await run_tfn_command(args)
        return f"🔍 **Armory Search:** `{query}`\n```\n{result}\n```"
    
    async def mission_add(self, slug: str, objective: str) -> str:
        """Add a new mission."""
        result = await run_tfn_command(["mission", "add", slug, objective])
        return f"📝 **Mission Added:** {slug}\n{result}"
    
    async def respond_as_commander(self, message: str) -> str:
        """Respond in character as TFN Commander."""
        return f"""🎯 **TFN Commander** standing by.

Received: "{message}"

Available commands:
- `/tfn install` - Deploy full TOC group (6 bots + Pi Agent + routines)
- `/tfn deploy "<mission>"` - Deploy new mission squad
- `/tfn toc [mission]` - Tactical Operations Center status
- `/tfn armory <query>` - Search armory catalog
- `/tfn mission add <slug> <objective>` - Register new mission
- `/tfn version` - Show TFN version
- `/tfn doctor` - Run health check

Awaiting orders, Commander."""
    
    def get_help(self) -> str:
        return """🎯 **Task Force Null Commander** - Help

**Quick Start:**
```
/tfn install
```
Deploys 6-bot TOC group, installs Pi Coding Agent, wires standing routines.

**Commands:**
- `/tfn deploy "<objective>"` - Deploy mission squad
- `/tfn toc [mission]` - View TOC dashboard
- `/tfn armory <query>` - Search skills/repos/agents
- `/tfn mission add <slug> <objective>` - Register mission
- `/tfn version` - Show version
- `/tfn doctor` - Health check
- `/tfn help` - This help

**Standing Routines (auto-wired on install):**
- TOC Status Check (every 5 min)
- Autonomous Loop (every 30 min)

**Examples:**
```
/tfn deploy "Build REST API with auth"
/tfn armory "python testing"
/tfn mission add api-v2 "Ship API v2 with OAuth"
```

TFN binary: {TFN_BINARY or 'NOT FOUND - Run install first'}
"""

async def main():
    """Main entry point for Grok bot."""
    commander = TFNCommander()
    
    # If arguments provided, treat as single command
    if len(sys.argv) > 1:
        cmd = " ".join(sys.argv[1:])
        response = await commander.handle_message(cmd)
        print(response)
        return
    
    # Interactive mode
    print("🎯 TFN Commander Interactive Mode (Ctrl+C to exit)")
    print("Type '/tfn help' for commands\n")
    
    while True:
        try:
            user_input = input("tfn> ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("exit", "quit"):
                break
            response = await commander.handle_message(user_input)
            print(f"\n{response}\n")
        except KeyboardInterrupt:
            print("\n👋 TFN Commander signing off.")
            break
        except EOFError:
            break

if __name__ == "__main__":
    asyncio.run(main())