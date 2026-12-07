"""Download penguins.csv from the official palmerpenguins GitHub repository (CC0 licence)."""
import urllib.request

URL = "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"
urllib.request.urlretrieve(URL, "penguins.csv")
print("Saved penguins.csv")
