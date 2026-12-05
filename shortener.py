"""URL Shortener — by Shabd Vyas. Uses the TinyURL API."""
import sys, urllib.parse, urllib.request

def shorten(url):
    api = "https://tinyurl.com/api-create.php?url=" + urllib.parse.quote(url, safe="")
    with urllib.request.urlopen(api) as r:
        return r.read().decode()

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://shabdvyas.in"
    print("Short URL:", shorten(url))
