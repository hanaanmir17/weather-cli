"""A simple command-line weather lookup tool using wttr.in (no API key needed)."""
import sys
import urllib.parse
import urllib.request
def get_weather(city):
  url = f"https://wttr.in/{urllib.parse.quote(city)}?format=3"
  with urllib.request.urlopen(url, timeout=10) as response:
    return response.read().decode("utf-8").strip()
def main():
  if len(sys.argv) < 2:
    print("Usage: python weather.py <city>")
    return
  city = " ".join(sys.argv[1:])
  try:
    print(get_weather(city))
  except Exception as exc:
    print(f"Could not fetch weather for '{city}': {exc}")
if __name__ == "__main__":
  main()
