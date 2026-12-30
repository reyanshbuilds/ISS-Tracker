import matplotlib
matplotlib.use("TkAgg")

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import requests
import threading
import time

latest_x = 0
latest_y = 0
geo = {}   # store country info here


def fetch_iss():
    global latest_x, latest_y, geo

    while True:
        try:
            # Get ISS coordinates
            data = requests.get("http://api.open-notify.org/iss-now.json").json()
            latest_x = float(data["iss_position"]["longitude"])
            latest_y = float(data["iss_position"]["latitude"])

            # Reverse geocode to get country
            url = f"https://nominatim.openstreetmap.org/reverse?lat={latest_y}&lon={latest_x}&format=json"
            geo = requests.get(url, headers={"User-Agent": "ISS-Tracker"}).json()

        except Exception as e:
            print("Error:", e)

        time.sleep(2)


# Start background thread
threading.Thread(target=fetch_iss, daemon=True).start()


# Matplotlib setup
fig, ax = plt.subplots()
ax.set_xlim(-180, 180)
ax.set_ylim(-90, 90)
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_title("Live ISS Tracker")

point, = ax.plot([], [], marker='o', color='red')
text = ax.text(0.02, 0.95, "", transform=ax.transAxes)
text2 = ax.text(0.02, 0.90, "", transform=ax.transAxes)


def update(frame):
    # Update ISS point
    point.set_data([latest_x], [latest_y])

    # Update coordinate text
    text.set_text(f"Lon: {latest_x:.2f}, Lat: {latest_y:.2f}")

    # Update country text
    country = geo.get("address", {}).get("country", "Over the ocean")
    text2.set_text(f"Country: {country}")

    return point, text, text2


ani = FuncAnimation(fig, update, interval=2000, cache_frame_data=False)

plt.show()

