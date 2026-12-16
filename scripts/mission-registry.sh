#!/bin/bash
# Mission Registry — publish, install, list, search, show operations for TFN Marketplace
# shellcheck disable=SC2034,SC2155

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MISSIONS_DIR="$REPO_ROOT/missions"

# Color helpers
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log()    { echo -e "${BLUE}[tfn]${NC} $*" >&2; }
ok()     { echo -e "${GREEN}[tfn]${NC} $*" >&2; }
warn()   { echo -e "${YELLOW}[tfn]${NC} $*" >&2; }
err()    { echo -e "${RED}[tfn]${NC} $*" >&2; }

# Parse mission metadata from mission.md
parse_mission_metadata() {
    local mission_dir="$1"
    if [[ ! -d "$mission_dir" ]] || [[ "$(basename "$mission_dir")" == "_template" ]]; then
        return 1
    fi

    local mission_md="$mission_dir/mission.md"
    if [[ ! -f "$mission_md" ]]; then
        return 1
    fi

    # Extract fields using simple awk/grep
    local slug
    slug=$(basename "$mission_dir")
    local objective=""
    local price=""
    local category=""
    local license_type="MIT"
    local status="unlisted"

    if grep -q "^\*\*Mission slug:" "$mission_md"; then
        objective=$(grep -A1 "^\*\*Objective:" "$mission_md" | tail -1 | sed 's/^ *//')
    fi

    # Parse custom fields from mission metadata (price, category, etc.)
    # Look for price field
    if grep -q "^## Price" "$mission_md" 2>/dev/null || grep -q "^\*\\*Price:\*\\*" "$mission_md" 2>/dev/null; then
        price=$(grep -i "price" "$mission_md" | head -1 | sed 's/.*:.*$//' | tr -d '[:space:]')
    fi

    # Look for category field
    if grep -q "^## Category" "$mission_md" 2>/dev/null || grep -q "^\*\\*Category:\*\\*" "$mission_md" 2>/dev/null; then
        category=$(grep -i "category" "$mission_md" | head -1 | sed 's/.*:.*$//' | tr -d '[:space:]')
    fi

    # Look for license field
    if grep -q "^## License" "$mission_md" 2>/dev/null || grep -q "^\*\\*License:\*\\*" "$mission_md" 2>/dev/null; then
        license_type=$(grep -i "license" "$mission_md" | head -1 | sed 's/.*:.*$//' | tr -d '[:space:]')
    fi

    # Look for status field
    if grep -q "^## Status" "$mission_md" 2>/dev/null || grep -q "^\*\\*Status:\*\\*" "$mission_md" 2>/dev/null; then
        status=$(grep -i "status" "$mission_md" | head -1 | sed 's/.*:.*$//' | tr -d '[:space:]')
    fi

    # Output as JSON for easy consumption
    printf '{"slug":"%s","objective":"%s","price":"%s","category":"%s","license":"%s","status":"%s"}\n' \
        "$slug" "$objective" "$price" "$category" "$license_type" "$status"
}

# List all missions
cmd_list() {
    log "Listing missions..."
    if [[ ! -d "$MISSIONS_DIR" ]]; then
        err "Missions directory not found: $MISSIONS_DIR"
        return 1
    fi

    for dir in "$MISSIONS_DIR"/*/; do
        [[ -d "$dir" ]] || continue
        local slug
        slug=$(basename "$dir")
        [[ "$slug" == "_template" ]] && continue

        # Try to parse metadata
        if metadata=$(parse_mission_metadata "$dir"); then
            local price category status
            price=$(echo "$metadata" | jq -r '.price // "N/A"')
            category=$(echo "$metadata" | jq -r '.category // "unlisted"')
            status=$(echo "$metadata" | jq -r '.status // "unlisted"')
            printf "%-30s price: %-10s category: %-15s status: %s\n" \
                "$slug" "$price" "$category" "$status"
        else
            printf "%-30s (no metadata)\n" "$slug"
        fi
    done | sort
}

# Search missions
cmd_search() {
    local query="$1"
    [[ -z "$query" ]] && { err "Usage: tfn mission search <query>"; return 1; }

    log "Searching missions for: $query"
    if [[ ! -d "$MISSIONS_DIR" ]]; then
        err "Missions directory not found"
        return 1
    fi

    for dir in "$MISSIONS_DIR"/*/; do
        [[ -d "$dir" ]] || continue
        local slug
        slug=$(basename "$dir")
        [[ "$slug" == "_template" ]] && continue

        if metadata=$(parse_mission_metadata "$dir"); then
            local category objective price
            category=$(echo "$metadata" | jq -r '.category')
            objective=$(echo "$metadata" | jq -r '.objective')

            # Case-insensitive match against slug, category, or objective
            if echo "$slug $category $objective" | grep -qi "$query"; then
                price=$(echo "$metadata" | jq -r '.price // "N/A"')
                printf "%s (category: %s, price: %s)\n" "$slug" "$category" "$price"
            fi
        fi
    done | sort
}

# Show mission details
cmd_show() {
    local slug="$1"
    [[ -z "$slug" ]] && { err "Usage: tfn mission show <slug>"; return 1; }
    [[ "$slug" == "_template" ]] && { err "Cannot show template"; return 1; }

    local mission_dir="$MISSIONS_DIR/$slug"
    if [[ ! -d "$mission_dir" ]]; then
        err "Mission not found: $slug"
        return 1
    fi

    if metadata=$(parse_mission_metadata "$mission_dir"); then
        echo "Mission: $slug"
        echo "========"
        echo "Objective: $(echo "$metadata" | jq -r '.objective')"
        echo "Price: $(echo "$metadata" | jq -r '.price // "Not set"')"
        echo "Category: $(echo "$metadata" | jq -r '.category // "unlisted"')"
        echo "License: $(echo "$metadata" | jq -r '.license // "MIT"')"
        echo "Status: $(echo "$metadata" | jq -r '.status // "unlisted"')"
    else
        # Fallback: show raw mission.md
        local mission_md="$mission_dir/mission.md"
        if [[ -f "$mission_md" ]]; then
            echo "Mission: $slug"
            echo "========"
            cat "$mission_md"
        else
            err "No mission.md found for $slug"
            return 1
        fi
    fi
}

# Publish a mission (make it available for purchase)
cmd_publish() {
    local slug="$1"
    local price="${2:-}"
    local category="${3:-}"

    [[ -z "$slug" ]] && { err "Usage: tfn mission publish <slug> --price <amount> [--category <cat>]"; return 1; }
    [[ -z "$price" ]] && { err "Price is required"; return 1; }

    local mission_dir="$MISSIONS_DIR/$slug"
    if [[ ! -d "$mission_dir" ]]; then
        err "Mission not found: $slug"
        return 1
    fi

    # Update mission status to "published"
    local mission_md="$mission_dir/mission.md"
    if [[ -f "$mission_md" ]]; then
        # Add or update status and price headers
        if grep -q "^\*\\*Status:" "$mission_md"; then
            sed -i "s/^\*\\*Status:.*/\*\\*Status: published/" "$mission_md"
        else
            sed -i '/^## Success Criteria/i\**Status:** published' "$mission_md"
        fi

        if grep -q "^\*\\*Price:" "$mission_md"; then
            sed -i "s/^\*\\*Price:.*/\*\\*Price: $price/" "$mission_md"
        else
            sed -i '/^## Left Limits/i\**Price:** $'"$price"'' "$mission_md"
        fi

        if [[ -n "$category" ]]; then
            if grep -q "^\*\\*Category:" "$mission_md"; then
                sed -i "s/^\*\\*Category:.*/\*\\*Category: $category/" "$mission_md"
            else
                sed -i '/^## Right Limits/i\**Category:** '"$category"'' "$mission_md"
            fi
        fi

        ok "Mission $slug published with price \$$price"
    else
        err "No mission.md found for $slug"
        return 1
    fi

    # Show payment redirect (skeleton - would integrate with Stripe in Phase 9b)
    printf "\n[yellow]Payment redirect skeleton - would redirect to Stripe checkout for $${price}${NC}\n"
    printf "[cyan]Mission is now listed in the Marketplace${NC}\n"
}

# Add (install) a mission package
cmd_add() {
    local target="${1:-}"
    [[ -z "$target" ]] && { err "Usage: tfn mission add <slug|@creator/mission>"; return 1; }

    local creator mission_slug amount="0"
    creator=$(echo "$target" | cut -d'/' -f1)
    mission_slug=$(echo "$target" | cut -d'/' -f2-)

    local mission_dir="$MISSIONS_DIR/${mission_slug#@}"
    if [[ ! -d "$mission_dir" ]]; then
        if [[ "$target" == @* ]]; then
            warn "Remote mission add: $target"
            printf "[yellow]Payment redirect to Stripe checkout for $${amount}${NC}\n"
            printf "[cyan]Adding mission after payment...${NC}\n"
            return 0
        fi
        err "Mission not found: $mission_slug"
        return 1
    fi

    if metadata=$(parse_mission_metadata "$mission_dir"); then
        local install_dest="$HOME/.local/share/tfn/missions/$mission_slug"
        mkdir -p "$install_dest"
        cp -r "$mission_dir"/* "$install_dest/" 2>/dev/null || true
        ok "Mission added: $mission_slug"
        return 0
    else
        err "Could not read mission metadata"
        return 1
    fi
}

# Upgrade (refresh) an installed mission package
cmd_upgrade() {
    local slug="${1:-}"
    [[ -z "$slug" ]] && { err "Usage: tfn mission upgrade <slug>"; return 1; }

    local installed="$HOME/.local/share/tfn/missions/$slug"
    local source="$MISSIONS_DIR/$slug"
    if [[ ! -d "$installed" ]]; then
        err "Mission not installed: $slug (run 'tfn mission add $slug' first)"
        return 1
    fi
    if [[ ! -d "$source" ]]; then
        warn "Source mission no longer available: $slug"
        return 1
    fi

    cp -r "$source"/* "$installed/" 2>/dev/null || true
    ok "Mission upgraded: $slug"
}

# Install a paid mission
cmd_install() {
    local creator_mission="$1"

    [[ -z "$creator_mission" ]] && { err "Usage: tfn mission install @creator/mission --pay <amount>"; return 1; }

    # Parse creator/mission
    local creator mission_slug
    creator=$(echo "$creator_mission" | cut -d'/' -f1)
    mission_slug=$(echo "$creator_mission" | cut -d'/' -f2-)

    local amount="${2:-}"
    [[ -z "$amount" ]] && { err "Amount is required"; return 1; }

    local mission_dir="$MISSIONS_DIR/${mission_slug#@}"
    if [[ ! -d "$mission_dir" ]]; then
        # Check if it's a remote/creator reference
        if [[ "$creator_mission" == @* ]]; then
            # Remote install - show payment redirect
            warn "Remote mission install: ${creator}/${mission_slug}"
            printf "[yellow]Payment redirect to Stripe checkout for $${amount}${NC}\n"
            printf "[cyan]Installing mission after payment...${NC}\n"
            return 0
        fi
        err "Mission not found: $mission_slug"
        return 1
    fi

    # Check mission status
    if metadata=$(parse_mission_metadata "$mission_dir"); then
        local status price
        status=$(echo "$metadata" | jq -r '.status')
        price=$(echo "$metadata" | jq -r '.price // "0"')

        if [[ "$status" != "published" ]]; then
            err "Mission '$mission_slug' is not published (status: $status). Cannot install."
            return 1
        fi

        if [[ "$price" == "0" ]] || [[ -z "$price" ]]; then
            # Free mission
            ok "Mission $mission_slug is free - installing without payment"
            # Copy/install the mission
            local install_dest="$HOME/.local/share/tfn/missions/$mission_slug"
            mkdir -p "$install_dest"
            cp -r "$mission_dir"/* "$install_dest/" 2>/dev/null || true
            ok "Mission installed to $install_dest"
            return 0
        fi

        # Paid mission - redirect to Stripe
        warn "Paid mission detected: $price"
        printf "[yellow]Redirecting to Stripe Checkout for $${amount}...${NC}\n"
        printf "[cyan]After payment, mission $mission_slug will be installed${NC}\n"
        printf "\n[yellow]Payment redirect skeleton${NC}\n"
        printf "[cyan]This would integrate with Stripe Connect in Phase 9b${NC}\n"
    else
        err "Could not read mission metadata"
        return 1
    fi
}

# Main dispatch
main() {
    local subcmd="${1:-}"
    shift || true

    case "$subcmd" in
        list)    cmd_list ;;
        search)  cmd_search "$@" ;;
        show)    cmd_show "$@" ;;
        add)     cmd_add "$@" ;;
        upgrade) cmd_upgrade "$@" ;;
        publish) cmd_publish "$@" ;;
        install) cmd_install "$@" ;;
        *)       err "Unknown subcommand: $subcmd. Use: list, search, show, add, upgrade, publish, install"; return 1 ;;
    esac
}

main "$@"