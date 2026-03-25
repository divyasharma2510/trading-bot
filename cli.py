import click
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_order

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--type", "order_type", required=True)
@click.option("--quantity", required=True, type=float)
@click.option("--price", type=float, default=None)
def run(symbol, side, order_type, quantity, price):
    try:
        validate_order(symbol, side, order_type, quantity, price)

        client = get_client()

        print("\n📌 Order Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price}")

        order = place_order(client, symbol, side, order_type, quantity, price)

        print("\n✅ Order Placed Successfully!")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice')}")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    run()