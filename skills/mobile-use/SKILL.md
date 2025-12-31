---
name: mobile-use
description: >
  Mobile GUI automation. Analyzes screenshots and returns coordinates for touch actions.
  Output is minimal plain text optimized for LLM agents.
license: MIT
compatibility: Requires LOOKIT_API_KEY, LOOKIT_MODEL, and LOOKIT_BASE_URL environment variables.
metadata:
  author: atom2ueki
  version: "0.1.0"
  category: gui-automation
allowed-tools: Bash Read WebFetch
---

# Mobile Use

Analyze mobile screenshots to get touch action instructions.

## Usage

```bash
lookit "tap the login button" -s mobile.png --mode mobile
lookit "swipe up to scroll" -s mobile.png --mode mobile
lookit "long press the message" -s mobile.png --mode mobile
```

## Output Format

```
click 540,960
```

```
swipe 500,800 to 500,200
```

```
long_press 540,960
```

```
system_button back
```

## Error Format

```
error: file not found: mobile.png
```

## Actions

| Action | Output Example |
|--------|----------------|
| `click` | `click 540,960` |
| `long_press` | `long_press 540,960` |
| `swipe` | `swipe 500,800 to 500,200` |
| `type` | `type "hello"` |
| `system_button` | `system_button back` |

## Parse Output

```bash
# Get tap coordinates
output=$(lookit "tap submit" -s mobile.png --mode mobile)
x=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f1)
y=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f2)

# Get swipe coordinates
output=$(lookit "swipe up" -s mobile.png --mode mobile)
# output: swipe 500,800 to 500,200
```
