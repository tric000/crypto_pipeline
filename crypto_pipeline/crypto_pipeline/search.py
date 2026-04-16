from fetch import search_coin


def prompt_coin_search() -> dict:
    print("\n" + "=" * 45)
    print("       CRYPTO TICK CHART — COIN SEARCH")
    print("=" * 45)

    while True:
        query = input("\nSearch for a coin (e.g. bitcoin, eth, sol): ").strip()

        if not query:
            print("Please enter something.")
            continue

        print(f"\nSearching for '{query}'...")
        results = search_coin(query)

        if not results:
            print("No results found. Try again.")
            continue

        print("\nResults:")
        for i, coin in enumerate(results):
            print(f"  [{i + 1}] {coin['name']} ({coin['symbol']})  —  id: {coin['id']}")

        print(f"  [0] Search again\n")

        choice = input("Pick a number: ").strip()

        if choice == "0":
            continue

        if not choice.isdigit() or not (1 <= int(choice) <= len(results)):
            print("Invalid choice. Try again.")
            continue

        selected = results[int(choice) - 1]
        print(f"\nSelected: {selected['name']} ({selected['symbol']})")
        return selected