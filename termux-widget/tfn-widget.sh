# Termux:Widget for TOC Status
# Displays Task Force Null mission status on the home screen
#

WIDGET_NAME="tfn-toc-widget"
WIDGET_DESCRIPTION="Task Force Null TOC Status"
WIDGET_UPDATE_INTERVAL=30  # seconds

# Widget content generator
generate_widget_content() {
    local mission_status="Idle"
    local active_mission=""
    local battery_level="N/A"
    
    # Check if tfn is initialized
    if [ -f "$HOME/.tfn/tfn.yaml" ]; then
        # Read active mission from tfn.yaml
        active_mission=$(grep 'active_slug' "$HOME/.tfn/tfn.yaml" 2>/dev/null | head -1 | cut -d':' -f2 | tr -d ' ')
        
        if [ -n "$active_mission" ] && [ -d "missions/$active_mission" ]; then
            # Read mission status
            if [ -f "missions/$active_mission/board.md" ]; then
                # Extract status from board.md
                mission_status="Active"
            fi
        fi
    fi
    
    # Check battery level if on Termux
    if command -v termux-battery-status &>/dev/null; then
        battery_info=$(termux-battery-status 2>/dev/null)
        if [ -n "$battery_info" ]; then
            battery_level=$(echo "$battery_info" | python3 -c "import sys, json; d=json.load(sys.stdin); print(f'{d.get('level', 'N/A')*100:.0f}%' 2>/dev/null || echo 'N/A')")
        fi
    fi
    
    # Generate widget HTML/Markdown
    cat << EOF
<div class="tfn-widget">
  <h3>tfn TOC</h3>
  <p>Mission: <strong>$mission_status</strong></p>
  <p>Active: $active_mission</p>
  <p>Battery: $battery_level</p>
</div>
EOF
}

# Run if executed directly
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    generate_widget_content
fi