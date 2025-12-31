---
name: ocr
description: >
  Text extraction from screenshots. Uses vision model to read and extract text content.
  Use when you need to read text, error messages, or any content from a screenshot.
license: MIT
compatibility: Requires LOOKIT_API_KEY, LOOKIT_MODEL, LOOKIT_BASE_URL environment variables.
metadata:
  author: atom2ueki
  version: "0.1.0"
  category: vision
allowed-tools: Bash Read
---

# OCR

Extract text from screenshots.

## Usage

```bash
lookit "read all text" -s screenshot.png --mode ocr
lookit "what is the error message" -s screenshot.png --mode ocr
lookit "extract the transaction history" -s screenshot.png --mode ocr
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
lookit "read all text" -s screenshot.png --mode ocr

# Extract specific content
lookit "what is the price" -s screenshot.png --mode ocr

# Check for text
text=$(lookit "read all text" -s screenshot.png --mode ocr)
if echo "$text" | grep -q "Success"; then
  echo "Found success message"
fi
```
