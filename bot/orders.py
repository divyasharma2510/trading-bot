from binance.enums import *
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(f"Placing {order_type} order: {symbol} {side} {quantity}")

        # 🔒 Validation for LIMIT orders
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")

            price = round(float(price), 2)

            # 💡 Prevent too low price (avoids Binance error)
            if symbol == "BTCUSDT" and price < 70000:
                raise ValueError("Limit price too low for BTCUSDT (must be >= 70000 approx)")

        # 🚀 MARKET ORDER
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )

        # 📊 LIMIT ORDER
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )

        else:
            raise ValueError("Unsupported order type")

        logger.info(f"Order response: {order}")
        return order

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise