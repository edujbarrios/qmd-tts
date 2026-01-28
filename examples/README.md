# QMD-TTS Examples

This directory contains example Quarto markdown files for testing the TTS converter.

## Files

- `sample_english.qmd` - English language example
- `sample_spanish.qmd` - Spanish language example

## Usage

Test with these examples:

```bash
# English example
qmd-tts sample_english.qmd

# Spanish example
qmd-tts sample_spanish.qmd -l es

# With preset
qmd-tts sample_english.qmd --preset us_slow -o slow_version.mp3
```

## Creating Your Own

To create your own .qmd files for audio generation:

1. Write your document in Quarto markdown format
2. Include YAML frontmatter (will be ignored)
3. Add your content with markdown formatting
4. Code blocks and inline code will be automatically removed
5. Run qmd-tts on your file

The tool will extract only the readable text content and convert it to speech.
