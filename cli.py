import argparse
import sys

from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import execute_order


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    return parser.parse_args()


def main():
    setup_logging()

    args = parse_arguments()

    print("\n-----------------------------")
    print("Order Summary")
    print("-----------------------------")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")
    if args.type == "LIMIT":
        print(f"Price    : {args.price}")
    print("-----------------------------")

    client = BinanceFuturesClient()

    try:
        response = execute_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        if response:
            print("\nOrder Placed Successfully!")
            print(f"Order ID       : {response.get('orderId')}")
            print(f"Status         : {response.get('status')}")
            print(f"Executed Qty   : {response.get('executedQty')}")
            print(f"Average Price  : {response.get('avgPrice')}")
        else:
            raise Exception("Empty response received from API")

    except Exception as e:
        print("\nOrder Failed!")
        print(f"Reason: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()