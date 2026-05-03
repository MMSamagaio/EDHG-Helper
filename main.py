#!/usr/bin/env python3
"""EDH Helper - Commander deck comparison and synergy tool."""

import argparse
from compara import main as compare_main
from sinergia import main as synergy_main, search_geral

def main():
    parser = argparse.ArgumentParser(description="EDH Helper")
    parser.add_argument("command", choices=["compare", "synergy", "search", "help"])

    if len(__import__('sys').argv) > 1 and __import__('sys').argv[1] == "compare":
        parser.add_argument("deck_path")
        parser.add_argument("colecao_path")
    elif len(__import__('sys').argv) > 1 and __import__('sys').argv[1] == "synergy":
        parser.add_argument("commander")
    elif len(__import__('sys').argv) > 1 and __import__('sys').argv[1] == "search":
        parser.add_argument("keywords", nargs="+", help="Search keywords")

    args = parser.parse_args()

    if args.command == "compare":
        compare_main(args.deck_path, args.colecao_path)
    elif args.command == "synergy":
        synergy_main(args.commander)
    elif args.command == "search":
        query = " ".join(args.keywords)
        search_geral(query)
    elif args.command == "help":
        print("Usage: edh-helper <command> [args]")
        print("Commands: compare, synergy, search, help")

if __name__ == "__main__":
    main()