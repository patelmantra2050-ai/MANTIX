import urllib.request
import urllib.error
from urllib.parse import urlparse

def check_headers():

    print("\n========== MANTIX WEB SECURITY CHECKER ==========")

    url = input("Enter Website URL: ").strip()

    if not url.startswith(("https://", "http://")):
        url = "https://" + url

    parsed = urlparse(url)

    if not parsed.hostname:
        print("Invalid Website URL!")
        return

    if parsed.scheme != "https":
        print("Warning: Website URL is not HTTPS.")

    try:
        request = urllib.request.Request(
            url,
            method="GET",
            headers={"User-Agent": "MANTIX-Security-Checker/1.0"}
        )

        with urllib.request.urlopen(
            request, timeout=10
        ) as response:

            print("\nWebsite:", parsed.hostname)
            print("Status Code:", response.status)

            headers = response.headers

            security_headers = [
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "X-Content-Type-Options",
                "X-Frame-Options",
                "Referrer-Policy"
            ]

            print("\n--- SECURITY HEADERS ---")

            for header in security_headers:

                if header in headers:
                    print("[+] PRESENT:", header)
                else:
                    print("[-] MISSING:", header)

            print("\nWeb Security Check Completed!")

    except urllib.error.URLError as error:
        print("Connection Error:", error)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":

    check_headers()
