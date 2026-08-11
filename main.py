import argparse
import urllib.request
import json

def get_weather(city):
    # This is a dummy example fetching a public test API or mocking data
    # In a real app, you would use OpenWeatherMap API etc.
    print(f"Fetching weather for {city}...")
    print(f"Weather in {city}: ☀️ Sunny, 25°C")

def main():
    parser = argparse.ArgumentParser(description="A simple Python CLI for Weather")
    parser.add_argument("city", type=str, help="The city to get the weather for")
    args = parser.parse_args()
    
    get_weather(args.city)

if __name__ == "__main__":
    main()
