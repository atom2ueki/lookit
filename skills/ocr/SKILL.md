---
name: ocr
description: >
  Text extraction from screenshots. Uses vision model to read and extract text content.
  Use when you need to read text, error messages, or any content from a screenshot.
license: MIT
compatibility: Self-contained. Binary auto-downloads on first run. Configure config/lookit.env with API settings.
metadata:
  author: atom2ueki
  version: "0.1.1"
  category: vision
allowed-tools: Bash Read
---

# OCR

Extract text from screenshots.

## Setup

```bash
cp config/lookit.env.example config/lookit.env
# Edit config/lookit.env with your API settings
```

## Usage

```bash
./bin/lookit "read all text" -s screenshot.png --mode ocr
./bin/lookit "what is the error message" -s screenshot.png --mode ocr
./bin/lookit "extract the transaction history" -s screenshot.png --mode ocr
```

## Output

Returns extracted text directly:

```
Welcome to the application.
Click here to continue.
```

## Examples

```bash
# Read all text
./bin/lookit "read all text" -s screenshot.png --mode ocr

# Extract specific content
./bin/lookit "what is the price" -s screenshot.png --mode ocr

# Check for text
text=$(./bin/lookit "read all text" -s screenshot.png --mode ocr)
if echo "$text" | grep -q "Success"; then
  echo "Found success message"
fi
```
