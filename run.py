#!/usr/bin/env python3
import sys
import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Image Background Remover - CLI, Web, or Desktop"
    )
    parser.add_argument(
        "mode",
        nargs="?",
        default="web",
        choices=["cli", "web", "desktop"],
        help="Choose interface mode (default: web)",
    )
    parser.add_argument(
        "args",
        nargs=argparse.REMAINDER,
        help="Arguments passed to the chosen mode",
    )

    args = parser.parse_args()

    if args.mode == "cli":
        from cli import main as cli_main
        sys.argv = [sys.argv[0]] + args.args
        cli_main()
    elif args.mode == "desktop":
        from desktop import run as desktop_run
        desktop_run()
    else:
        from web import run as web_run
        host = "127.0.0.1"
        port = 5050
        debug = False
        if args.args:
            for item in args.args:
                if item.startswith("--host="):
                    host = item.split("=", 1)[1]
                elif item.startswith("--port="):
                    port = int(item.split("=", 1)[1])
                elif item == "--debug":
                    debug = True
        web_run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    main()
