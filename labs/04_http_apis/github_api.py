"""Read public GitHub API metadata without an API token."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def main():
    url = "https://api.github.com"
    request = Request(url, headers={"User-Agent": "python-development-lab"})

    try:
        with urlopen(request, timeout=10) as response:
            print("HTTP status:", response.status)
            data = json.load(response)
    except HTTPError as error:
        print("The server returned HTTP", error.code)
    except URLError as error:
        print("Could not reach the API:", error.reason)
    except TimeoutError:
        print("The request timed out.")
    except json.JSONDecodeError:
        print("The server did not return valid JSON.")
    else:
        print("Current user endpoint:", data.get("current_user_url"))


if __name__ == "__main__":
    main()
