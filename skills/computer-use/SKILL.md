---
name: computer-use
description: >
  GUI grounding for desktop. Analyzes screenshots and returns pixel coordinates for mouse/keyboard actions.
  Use when you need to find where to click, type, or scroll on a desktop screenshot.
license: MIT
compatibility: Self-contained. Binary auto-downloads on first run. Configure config/lookit.env with API settings.
metadata:
  author: atom2ueki
  version: "0.1.1"
  category: vision
allowed-tools: Bash Read
---

# Computer Use

Find GUI coordinates from desktop screenshots.

## Setup

```bash
cp config/lookit.env.example config/lookit.env
# Edit config/lookit.env with your API settings
```

## Usage

```bash
./bin/lookit "click the submit button" -s screenshot.png --mode computer
./bin/lookit "type hello in the search box" -s screenshot.png --mode computer
./bin/lookit "scroll down" -s screenshot.png --mode computer
```

## Output

```
left_click 960,324
type "hello world"
key Control+c
scroll -100
```

## Actions

| Action | Example |
|--------|---------|
| `left_click` | `left_click 960,324` |
| `right_click` | `right_click 960,324` |
| `double_click` | `double_click 960,324` |
| `type` | `type "hello"` |
| `key` | `key Control+c` |
| `scroll` | `scroll -100` |
| `mouse_move` | `mouse_move 960,324` |

## Parse Coordinates

```bash
output=$(./bin/lookit "click submit" -s screenshot.png --mode computer)
x=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f1)
y=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f2)
```
