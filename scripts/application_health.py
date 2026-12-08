import argparse
import time
from datetime import datetime
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

DEFAULT_URL = "https://wisecow.oralai.site"
TIMEOUT = 10


def check_application(url):
    print("=" * 50)
    print("       APPLICATION HEALTH CHECK REPORT")
    print("=" * 50)

    print("Timestamp:", datetime.now().isoformat())
    print("Application URL:", url)

    start = time.monotonic()
    healthy = False

    try:
        with urlopen(url, timeout=TIMEOUT) as response:
            status = response.status

            print(f"HTTP Status Code: {status}")
            print(f"Final URL: {response.geturl()}")

            if 200 <= status < 300:
                print("APPLICATION STATUS: UP")
                healthy = True
            else:
                print("APPLICATION STATUS: DOWN")

    except HTTPError as error:
        print(f"HTTP Status Code: {error.code}")
        print("APPLICATION STATUS: DOWN")
        print(f"Reason: {error.reason}")

    except (URLError, TimeoutError, OSError, ValueError) as error:
        print("APPLICATION STATUS: DOWN")
        print(f"Reason: {error}")

    elapsed = time.monotonic() - start
    print(f"Response Time: {elapsed:.3f} seconds")
    print("=" * 50)

    return 0 if healthy else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Check application availability"
    )

    parser.add_argument(
        "url", nargs="?", default=DEFAULT_URL
    )

    args = parser.parse_args()
    raise SystemExit(check_application(args.url))
