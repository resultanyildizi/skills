# My Claude Code Skills

My personal collection of custom skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). These extend my CLI workflow with image processing, AI generation, and developer utilities.

## Skills

### `/dominant-color`
My go-to for extracting color palettes from images. Super useful when I need to match UI colors to an existing image or generate theme colors.

```bash
/dominant-color hero-image.png -n 8 -f hex --json
```

Outputs dominant colors in hex, rgb, or as a full palette. I use this a lot for design work.

### `/nano-banana-pro`
AI image generation and editing powered by Google's Gemini 3 Pro Image. I use this for quick mockups, placeholder art, and iterating on visual ideas without leaving the terminal.

```bash
/nano-banana-pro "minimalist logo for a coffee shop, clean lines, modern"
```

Supports editing existing images too - just describe what changes you want. Works at 1K/2K/4K resolution.

**Setup:** Set `GEMINI_API_KEY` in your environment.

### `/placeholder-image`
Quick way to grab placeholder images from Lorem Picsum. Saves time when prototyping UIs.

```bash
/placeholder-image 5 --fhd --grayscale
```

Supports resolution presets (--hd, --fhd, --2k, --4k, --5k), grayscale, and blur effects.

### `/skill-creator`
Meta-skill for creating new skills. Walks through the setup process and generates the proper structure.

```bash
/skill-creator awesome-new-skill
```

## Setup

These skills live in `~/.claude/skills/`. If you want to use them, just clone or copy the folders there.

## Creating Your Own

Skills are just markdown files with some frontmatter. Structure:

```
~/.claude/skills/
  my-skill/
    skill.md          # The skill definition
    scripts/          # Optional helper scripts
```

Check out `/skill-creator` or any of my existing skills for examples.

## Dependencies

- Python 3.10+
- [uv](https://github.com/astral-sh/uv) for running Python scripts
- `curl` for placeholder-image
- `GEMINI_API_KEY` for nano-banana-pro
