---
name: computer-use
description: >
  Desktop GUI automation. Analyzes screenshots and returns coordinates for mouse/keyboard actions.
  Output is minimal plain text optimized for LLM agents.
license: MIT
compatibility: Requires LOOKIT_API_KEY, LOOKIT_MODEL, and LOOKIT_BASE_URL environment variables.
metadata:
  author: atom2ueki
  version: "0.1.0"
  category: gui-automation
allowed-tools: Bash Read WebFetch
---

# Computer Use

Analyze desktop screenshots to get GUI action instructions.

## Usage

```bash
lookit "click the submit button" -s screenshot.png --mode computer
lookit "type hello in the search box" -s screenshot.png --mode computer
lookit "scroll down" -s screenshot.png --mode computer
```

## Output Format

```
left_click 960,324
```

```
type "hello world"
```

```
key Control+c
```

```
scroll -100
```

## Error Format

```
error: file not found: screenshot.png
```

## Actions

| Action | Output Example |
|--------|----------------|
| `left_click` | `left_click 960,324` |
| `right_click` | `right_click 960,324` |
| `double_click` | `double_click 960,324` |
| `type` | `type "hello"` |
| `key` | `key Control+c` |
| `scroll` | `scroll -100` |
| `mouse_move` | `mouse_move 960,324` |

## Parse Output

```bash
# Get coordinates
output=$(lookit "click submit" -s screenshot.png --mode computer)
x=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f1)
y=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f2)
```
