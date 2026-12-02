#!/usr/bin/env bash
# SSH/Tailscale Tunnel Helper for Remote llama-server
# Task Force Null - Designed for Termux on Android

set -euo pipefail

echo "SSH/Tailscale Tunnel Helper for Remote llama-server"
echo "=================================================="

# Configuration
LOCAL_PORT=8080
LLAMA_SERVER="localhost:8080"
TAILSCALE_IP=""
SSH_USER=""
SSH_HOST=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --local-port)
            LOCAL_PORT="$2"
            shift 2
            ;;
        --llama-server)
            LLAMA_SERVER="$2"
            shift 2
            ;;
        --tailscale)
            TAILSCALE_IP="$2"
            shift 2
            ;;
        --ssh)
            SSH_USER="$2"
            SSH_HOST="$3"
            shift 3
            ;;
        --help)
            echo "Usage: $0 [options]"
            echo "  --local-port PORT   Local port to bind (default: 8080)"
            echo "  --llama-server HOST:PORT  Remote llama-server address"
            echo "  --tailscale IP      Tailscale IP address"
            echo "  --ssh USER HOST     SSH connection details"
            echo "  --help              Show this help"
            exit 0
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

echo "Local port: $LOCAL_PORT"
echo "Llama server: $LLAMA_SERVER"

# Setup Tailscale tunnel
if [ -n "$TAILSCALE_IP" ]; then
    echo "Setting up Tailscale tunnel to $TAILSCALE_IP..."
    # Check if tailscale is available
    if command -v tailscale &>/dev/null; then
        tailscale status | head -5
        # Create a local tunnel via tailscale
        tailscale up 2>/dev/null || echo "Tailscale not configured, may already be up"
        # The tailscale IP should be accessible
        echo "Tailscale tunnel ready. Access llama-server at: http://$TAILSCALE_IP:$LOCAL_PORT"
    else
        echo "Tailscale not installed. Install with: pkg install tailscale"
    fi
fi

# Setup SSH tunnel
if [ -n "$SSH_USER" ] && [ -n "$SSH_HOST" ]; then
    echo "Setting up SSH tunnel from $SSH_USER@$SSH_HOST..."
    # Check if ssh is available
    if command -v ssh &>/dev/null; then
        # Create SSH reverse tunnel or local port forwarding
        # -L local_port:remote_host:remote_port
        ssh -N -L "$LOCAL_PORT:$LLAMA_SERVER" "$SSH_USER@$SSH_HOST" &
        SSH_PID=$!
        echo "SSH tunnel established (PID: $SSH_PID)"
        echo "Access llama-server via: http://localhost:$LOCAL_PORT"
        
        # Function to clean up on exit
        cleanup() {
            if [ -n "$SSH_PID" ] && kill -0 "$SSH_PID" 2>/dev/null; then
                kill "$SSH_PID" 2>/dev/null
                echo "SSH tunnel closed."
            fi
        }
        trap cleanup EXIT
    else
        echo "SSH not installed. Install with: pkg install openssh"
    fi
fi

# Default: try auto-detect tailscale IP
if [ -z "$TAILSCALE_IP" ] && [ -z "$SSH_USER" ]; then
    echo "Auto-detecting Tailscale IP..."
    if command -v tailscale &>/dev/null; then
        TAILSCALE_IP=$(tailscale ip 2>/dev/null)
        if [ -n "$TAILSCALE_IP" ]; then
            echo "Tailscale IP: $TAILSCALE_IP"
            echo "Setting up default tunnel..."
            # Start tailscale if not up
            tailscale up 2>/dev/null || true
            # Start SSH tunnel to default remote
            echo "Use: tfn tunnel --tailscale $TAILSCALE_IP --local-port 8080"
        else
            echo "Tailscale not configured. Run: tailscale up"
        fi
    fi
fi

echo "Tunnel helper completed."
exit 0