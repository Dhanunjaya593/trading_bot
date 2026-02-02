import argparse
import logging

from bot.client import BinanceFuturesClient
from bot.orders import create_order_payload
from bot.logging_config import setup_logging


def main():
    logger = logging.getLogger(__name__)

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        client = BinanceFuturesClient()

        order_data = create_order_payload(
            symbol=args.symbol,
            side=args.side.upper(),
            order_type=args.type.upper(),
            quantity=args.quantity,
            price=args.price
        )

        print("\nOrder Request Summary:")
        for k, v in order_data.items():
            print(f"{k}: {v}")

        response = client.place_order(**order_data)

        print("\nOrder Response:")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

        print("\n✅ Order placed successfully")

    except Exception as e:
        logger.exception("Order failed")
        print(f"\n❌ Order failed: {e}")


if __name__ == "__main__":
    setup_logging()
    main()
