#!/usr/bin/env python3
"""EDH Helper - Commander deck comparison and synergy tool."""

import argparse

def main():
    parser = argparse.ArgumentParser(description="EDH Helper")
    parser.add_argument("command", choices=["compare", "synergy", "search", "help"])
    args = parser.parse_args()

    if args.command == "help":
        print("Usage: edh-helper <command> [args]")
        print("Commands: compare, synergy, search, help")

if __name__ == "__main__":
    main()