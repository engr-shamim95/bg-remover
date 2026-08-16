import argparse
from pathlib import Path
from core import remove_bg


def main():
    parser = argparse.ArgumentParser(
        description="Remove image background from the command line."
    )
    parser.add_argument("input", type=str, help="Path to input image")
    parser.add_argument(
        "-o", "--output", type=str, default=None, help="Path to output image"
    )
    parser.add_argument(
        "--alpha-matting",
        action="store_true",
        help="Use alpha matting for better edge quality",
    )
    parser.add_argument(
        "--bgcolor",
        type=str,
        default=None,
        help="Background color as R,G,B,A (e.g. 255,0,0,255 for red)",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: {args.input} not found.")
        return

    output_path = args.output
    if output_path is None:
        stem = input_path.stem
        output_path = input_path.with_name(f"{stem}_nobg.png")
    else:
        output_path = Path(output_path)

    bgcolor = None
    if args.bgcolor:
        parts = tuple(int(x) for x in args.bgcolor.split(","))
        bgcolor = parts

    print(f"Removing background from: {input_path}")
    result = remove_bg(
        str(input_path), str(output_path), alpha_matting=args.alpha_matting, bgcolor=bgcolor
    )
    print(f"Saved to: {result}")


if __name__ == "__main__":
    main()
