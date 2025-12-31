---
name: ocr
description: >
  OCR text extraction. Analyzes screenshots and returns extracted text.
  Output is plain text optimized for LLM agents.
license: MIT
compatibility: Requires LOOKIT_API_KEY, LOOKIT_MODEL, and LOOKIT_BASE_URL environment variables.
metadata:
  author: atom2ueki
  version: "0.1.0"
  category: text-extraction
allowed-tools: Bash Read WebFetch
---

# OCR

Extract text from screenshots.

## Usage

```bash
lookit "read all text" -s screenshot.png --mode ocr
lookit "what is the error message" -s screenshot.png --mode ocr
lookit "read the title" -s screenshot.png --mode ocr
```

## Output Format

Returns extracted text directly:

```
Welcome to the application...
```

## Error Format

```
error: file not found: screenshot.png
```

## Examples

```bash
# Read all text
lookit "read all text" -s screenshot.png --mode ocr
# Output: Welcome to the application. Click here to continue.

# Extract specific content
lookit "what is the error message" -s screenshot.png --mode ocr
# Output: Error: Invalid credentials

# Check for specific text
text=$(lookit "read all text" -s screenshot.png --mode ocr)
if echo "$text" | grep -q "Success"; then
  echo "Found success message"
fi
```
