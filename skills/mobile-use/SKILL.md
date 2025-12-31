---
name: mobile-use
description: >
  GUI grounding for mobile. Analyzes screenshots and returns pixel coordinates for touch actions.
  Use when you need to find where to tap, swipe, or long press on a mobile screenshot.
license: MIT
compatibility: Requires LOOKIT_API_KEY, LOOKIT_MODEL, LOOKIT_BASE_URL environment variables.
metadata:
  author: atom2ueki
  version: "0.1.0"
  category: vision
allowed-tools: Bash Read
---

# Mobile Use

Find GUI coordinates from mobile screenshots.

## Usage

```bash
lookit "tap the login button" -s mobile.png --mode mobile
lookit "swipe up to scroll" -s mobile.png --mode mobile
lookit "long press the message" -s mobile.png --mode mobile
```

## Output

```
click 540,960
swipe 500,800 to 500,200
long_press 540,960
system_button back
```

## Actions

| Action | Example |
|--------|---------|
| `click` | `click 540,960` |
| `long_press` | `long_press 540,960` |
| `swipe` | `swipe 500,800 to 500,200` |
| `type` | `type "hello"` |
| `system_button` | `system_button back` |

## Parse Coordinates

```bash
output=$(lookit "tap submit" -s mobile.png --mode mobile)
x=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f1)
y=$(echo "$output" | cut -d' ' -f2 | cut -d',' -f2)
```
