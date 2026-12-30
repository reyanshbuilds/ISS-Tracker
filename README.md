# Live ISS Tracker 🛰️

A lightweight Python desktop application that tracks the **International Space Station (ISS)** using live location data and displays its longitude and latitude on an animated Matplotlib plot.

## Features

- Fetches the ISS's current latitude and longitude from the Open Notify API.
- Updates the plotted position approximately every two seconds.
- Displays coordinates directly on the chart.
- Attempts to identify the country below the ISS using OpenStreetMap Nominatim reverse geocoding.
- Displays **Over the ocean** when no country is available in the geocoding response.
- Uses a background thread for API requests so the chart can update independently.

## Requirements

- Python 3
- A desktop environment that supports Tkinter / the Matplotlib `TkAgg` backend
- Internet access to retrieve live ISS coordinates and reverse-geocoding results

### Python dependencies

- `matplotlib`
- `requests`

The `threading` and `time` modules are included with Python.

## Installation

1. Download or clone the project and locate `ISSTracker.py`.
2. (Recommended) Create a virtual environment:

   **Windows PowerShell**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required packages:

   ```bash
   python -m pip install matplotlib requests
   ```

   On some Linux systems, you may also need to install the system-provided Tkinter package for Python.

## Run the application

From the directory containing the script:

```bash
python ISSTracker.py
```

A desktop plot titled **Live ISS Tracker** opens. The red dot represents the latest retrieved ISS position.

## How it works

1. A daemon thread repeatedly requests ISS position data from the Open Notify endpoint.
2. The script extracts longitude and latitude from the response.
3. It sends those coordinates to the Nominatim reverse-geocoding endpoint to look for a country.
4. A Matplotlib animation refreshes the red marker and coordinate/country labels every 2,000 milliseconds.
5. API exceptions are printed to the terminal; the polling loop continues.

### Chart interpretation

- **X-axis:** Longitude, from -180° to 180°
- **Y-axis:** Latitude, from -90° to 90°
- **Red dot:** Latest fetched ISS position
- **Text labels:** Longitude, latitude, and country (if available)

**Note:** This is a coordinate plot, not a geographic map. It does not display coastlines, borders, or an orbital path.

## APIs used

| Service | Purpose | Endpoint |
| --- | --- | --- |
| Open Notify | ISS position | `http://api.open-notify.org/iss-now.json` |
| OpenStreetMap Nominatim | Reverse geocoding | `https://nominatim.openstreetmap.org/reverse` |

The script sends `User-Agent: ISS-Tracker` with Nominatim requests.

## Configuration

The source currently uses a two-second polling delay:

```python
time.sleep(2)
```

And a two-second animation refresh:

```python
ani = FuncAnimation(fig, update, interval=2000, cache_frame_data=False)
```

**Important:** The script also makes a Nominatim reverse-geocoding request on each polling cycle. Before deploying or running continuously, review Nominatim's current usage policy and adjust request frequency, caching, and identification accordingly.

## Known limitations

- The initial plotted coordinates are `(0, 0)` until the first successful API response.
- If an API request fails, the last retrieved values may remain on screen.
- Reverse geocoding can return no country, especially over oceans; **Over the ocean** is a fallback label, not a verified ocean classification.
- The position is updated at intervals rather than continuously.
- The code does not include HTTP timeouts or explicit response-status validation.
- The location variables are shared between the worker thread and plotting function without synchronization.
- The `TkAgg` backend requires a compatible GUI environment; headless servers may not support it.

## Troubleshooting

**No chart window opens**
- Run the script in a desktop Python environment with Tk support.
- Verify that Matplotlib and Tkinter are available.

**Coordinates stay at zero or stop changing**
- Check internet connectivity and inspect terminal output for API errors.
- Verify that the Open Notify endpoint is reachable.

**Country shows “Over the ocean”**
- Nominatim may not provide a country for the coordinates. This can be normal over water or when reverse geocoding is unavailable.

**Requests fail or become rate-limited**
- Review the API providers' usage policies, reduce request frequency where needed, and add appropriate caching and error handling before broader deployment.

## Project structure

```text
ISS-Tracker/
├── ISSTracker.py
└── README.md
```

## Potential enhancements

- Add a world map background.
- Show a timestamp for the last successful update.
- Add request timeouts and more detailed error messages.
- Cache reverse-geocoding results and comply with service rate limits.
- Track and draw recent ISS positions as a trail.

## License

No license information was provided with the script. Add a `LICENSE` file if you plan to publish it under a specific license.
