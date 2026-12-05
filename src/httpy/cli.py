import argparse
import httpx

def get(args):
    try:
        response = httpx.get(args.url, follow_redirects=True)

        print(f"status: {response.status_code}")

        if args.headers:
            print("\n--- Headers ---")
            for clave, valor in response.headers.items():
                print(f"{clave}: {valor}")

            print("\n--- Body ---")
            print(response.text)
    except httpx.RequestError as exc:
        print(f"Error to get {exc.request.url!r}")

def main():
    parser = argparse.ArgumentParser(description="HTTPy a lightweight command-line API client written in Python.")

    subparsers = parser.add_subparsers(dest="method", required=True)

    parser_get = subparsers.add_parser("get", help="Make a GET peticion")
    parser_get.add_argument('url', help="URL")
    parser_get.add_argument("-i", "--headers", action="store_true")

    parser_get.set_defaults(func=get)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
