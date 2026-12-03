"""--live: viens mēģinājums, skaidri marķēts rezerves variants."""
import sys
import requests
from api_tools import RECIPES_URL, get_json, load_sample, valid_recipes

def read_recipes(live=False):
    if live:
        try:
            # limit=10 apzināti pieprasa tikai vienu lapu.
            return valid_recipes(get_json(RECIPES_URL, {"limit": 10}))
        except requests.exceptions.JSONDecodeError:
            print("Atbilde nav derīgs JSON.")
        except requests.exceptions.RequestException as error:
            print("Tīkla vai HTTP kļūda:", type(error).__name__)
        except ValueError as error:
            print("Datu struktūras kļūda:", error)
        print("Izmantojam fiktīvus lokālos datus, nevis aktuālo atbildi.")
    return valid_recipes(load_sample("api_recipes_sample.json"))

if __name__ == "__main__":
    print("Derīgi ieraksti:", len(read_recipes("--live" in sys.argv)))
