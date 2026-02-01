#!/usr/bin/env python3
"""Extract dominant colors from an image."""

import argparse
import json
import sys
from colorthief import ColorThief


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    """Convert RGB tuple to hex color code."""
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def format_color(rgb: tuple[int, int, int], fmt: str) -> str:
    """Format a color based on output format."""
    if fmt == "hex":
        return rgb_to_hex(rgb)
    elif fmt == "rgb":
        return f"rgb({rgb[0]}, {rgb[1]}, {rgb[2]})"
    elif fmt == "tuple":
        return str(rgb)
    else:
        return f"{rgb_to_hex(rgb)} (RGB: {rgb})"


def output_json(dominant: tuple, palette: list) -> None:
    """Output colors as JSON."""
    result = {
        "dominant": {
            "hex": rgb_to_hex(dominant),
            "rgb": list(dominant),
        },
        "palette": [
            {"hex": rgb_to_hex(c), "rgb": list(c)}
            for c in palette
        ],
    }
    print(json.dumps(result, indent=2))


def output_text(dominant: tuple, palette: list, fmt: str) -> None:
    """Output colors as formatted text."""
    print(f"Dominant: {format_color(dominant, fmt)}")
    print(f"\nPalette:")
    for i, color in enumerate(palette, 1):
        print(f"  {i}. {format_color(color, fmt)}")


def main():
    parser = argparse.ArgumentParser(
        description="Extract dominant colors from an image",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s image.png
  %(prog)s image.jpg -n 8
  %(prog)s image.png --format hex
  %(prog)s image.png --json
        """,
    )
    parser.add_argument("image", help="Path to the image file")
    parser.add_argument(
        "-n", "--count",
        type=int,
        default=5,
        help="Number of colors to extract (default: 5)",
    )
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=1,
        choices=range(1, 11),
        metavar="1-10",
        help="Quality of color extraction, 1=best (default: 1)",
    )
    parser.add_argument(
        "-f", "--format",
        choices=["hex", "rgb", "tuple", "full"],
        default="full",
        help="Output format for colors (default: full)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON",
    )
    parser.add_argument(
        "--dominant-only",
        action="store_true",
        help="Only output the dominant color",
    )

    args = parser.parse_args()

    try:
        color_thief = ColorThief(args.image)
        dominant = color_thief.get_color(quality=args.quality)

        if args.dominant_only:
            if args.json:
                print(json.dumps({"hex": rgb_to_hex(dominant), "rgb": list(dominant)}))
            else:
                print(format_color(dominant, args.format))
            return

        palette = color_thief.get_palette(color_count=args.count, quality=args.quality)

        if args.json:
            output_json(dominant, palette)
        else:
            output_text(dominant, palette, args.format)

    except FileNotFoundError:
        print(f"Error: Image not found: {args.image}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
