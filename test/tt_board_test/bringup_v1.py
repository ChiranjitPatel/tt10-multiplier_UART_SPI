import network
import urequests
import os

# 1. Check if the shuttles folder exists on the board, create it if missing
try:
    os.mkdir('/shuttles')
except:
    pass

print("Downloading shuttle mapping configuration...")

# 2. Fetch the design map directly from the Tiny Tapeout repository
# Note: If your project was from TT08, change "tt09.json" to "tt08.json" below
shuttle_file = "tt09.json"
url = f"https://githubusercontent.com{shuttle_file}"

try:
    response = urequests.get(url)
    if response.status_code == 200:
        with open(f"/shuttles/{shuttle_file}", "w") as f:
            f.write(response.text)
        print(f"Successfully downloaded and saved {shuttle_file} to your board!")
        print("Please restart the board. You can now use your project by name!")
    else:
        print(f"Failed to fetch data. HTTP Status: {response.status_code}")
except Exception as e:
    print(f"Download failed. Check your computer's internet connection. Error: {e}")
