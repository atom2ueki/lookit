#!/bin/bash
# Build lookit as a standalone binary using PyInstaller
#
# Usage:
#   ./scripts/build-binary.sh          # Build for current platform
#   ./scripts/build-binary.sh --all    # Build for all platforms (requires each OS)
#
# Prerequisites:
#   pip install pyinstaller
#   pip install -e .

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Output to dist/ by default, or specify a skill folder
# Usage: ./scripts/build-binary.sh [skill-name]
# Example: ./scripts/build-binary.sh computer-use
if [ -n "$1" ]; then
  OUTPUT_DIR="$PROJECT_ROOT/skills/$1/.bin"
else
  OUTPUT_DIR="$PROJECT_ROOT/dist"
fi

# Detect platform
OS="$(uname -s)"
ARCH="$(uname -m)"

# Normalize architecture
case "$ARCH" in
  x86_64|amd64) ARCH="x86_64" ;;
  arm64|aarch64) ARCH="arm64" ;;
esac

PLATFORM="${OS}-${ARCH}"
BINARY_NAME="lookit-$PLATFORM"

echo "Building lookit for $PLATFORM..."
echo ""

# Change to project root
cd "$PROJECT_ROOT"

# Use venv binaries if available
if [ -d ".venv/bin" ]; then
  PYTHON=".venv/bin/python"
  PYINSTALLER=".venv/bin/pyinstaller"
else
  PYTHON="python"
  PYINSTALLER="pyinstaller"
fi

# Check PyInstaller is installed
if [ ! -x "$PYINSTALLER" ] && ! command -v pyinstaller &>/dev/null; then
  echo "error: PyInstaller not found"
  echo ""
  echo "Install it with:"
  echo "  uv pip install pyinstaller"
  exit 1
fi

# Ensure package is installed
if ! $PYTHON -c "import lookit" &>/dev/null; then
  echo "Installing lookit package..."
  uv pip install -e . --quiet
fi

# Build with PyInstaller
echo "Running PyInstaller..."
$PYINSTALLER \
  --onefile \
  --name "$BINARY_NAME" \
  --distpath "$OUTPUT_DIR" \
  --workpath "$PROJECT_ROOT/build/pyinstaller" \
  --specpath "$PROJECT_ROOT/build/pyinstaller" \
  --hidden-import=langchain_core \
  --hidden-import=langchain_core.messages \
  --hidden-import=langchain_core.tools \
  --hidden-import=langchain_openai \
  --hidden-import=pydantic \
  --hidden-import=PIL \
  --hidden-import=dotenv \
  --collect-submodules=langchain_core \
  --collect-submodules=langchain_openai \
  --collect-submodules=pydantic \
  --clean \
  --noconfirm \
  src/lookit/cli.py

echo ""
echo "Build complete!"
echo ""
echo "Binary location: $OUTPUT_DIR/$BINARY_NAME"
echo "Binary size: $(du -h "$OUTPUT_DIR/$BINARY_NAME" | cut -f1)"
echo ""
echo "Test it with:"
echo "  $OUTPUT_DIR/$BINARY_NAME --help"
