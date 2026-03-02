import time
import hmac
import hashlib
import logging
import requests
from urllib.parse import urlencode


from bot.config import BINANCE_API_KEY, BINANCE_SECRET_KEY, BASE_URL

class BinanceFuturesClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": BINANCE_API_KEY
        })

    def _generate_signature(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)

        query_string = urlencode(params)

        signature = hmac.new(
            BINANCE_SECRET_KEY.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

        params["signature"] = signature
        return params

    def _post(self, endpoint: str, params: dict):
        url = f"{self.base_url}{endpoint}"

        try:
            signed_params = self._generate_signature(params)

            logging.info(
                "POST %s | Payload=%s",
                endpoint,
                signed_params
            )

            response = self.session.post(url, params=signed_params)
            data = response.json()

            logging.info("Response | %s", data)

            if response.status_code != 200:
                error_code = data.get("code")
                error_msg = data.get("msg")
                raise Exception(f"Binance API Error {error_code}: {error_msg}")

            return data

        except requests.RequestException as e:
            logging.error("Network Error: %s", str(e))
            raise Exception("Network error occurred")

        except Exception as e:
            logging.error("API Error: %s", str(e))
            raise

    def place_order(self,
                    symbol: str,
                    side: str,
                    order_type: str,
                    quantity: float,
                    price: float = None
        ):

        endpoint = "/fapi/v1/order"

        payload = {
            "symbol" : symbol,
            "side" : side,
            "type" : order_type,
            "quantity" : quantity,
        }

        if order_type == "LIMIT":
            payload["price"] = price
            payload["timeInForce"] = "GTC"

        return self._post(endpoint,payload) 