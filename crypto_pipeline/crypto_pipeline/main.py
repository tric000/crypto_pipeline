from search import prompt_coin_search
from visualize import build_chart


def main():
    coin = prompt_coin_search()
    coin_id = coin["id"]
    print(f"\nOpening chart for {coin['name']} ({coin['symbol']})...")
    build_chart(coin, coin_id)


if __name__ == "__main__":
    main()