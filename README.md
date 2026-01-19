**README**
==========

### Geocoding Script
Convert addresses to coordinates with this Python script.

**Description:**
A simple geocoding script that converts addresses to latitude and longitude coordinates using the Google Maps API.

**Features:**

* Converts addresses to coordinates
* Uses Google Maps API for geocoding
* Handles multiple address formats

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

```python
import geocode

# Convert address to coordinates
result = geocode.geocode('1600 Amphitheatre Parkway, Mountain View, CA')

# Print the result
print(f'Latitude: {result.latitude}, Longitude: {result.longitude}')
```

```python
import geocode

# Get coordinates for multiple addresses
results = geocode.geocode(['1600 Amphitheatre Parkway, Mountain View, CA', '123 Main St, Anytown, USA'])

# Print the results
for i, result in enumerate(results):
    print(f'Address {i+1}: Latitude: {result.latitude}, Longitude: {result.longitude}')
```

**Note:** This script requires a valid Google Maps API key to work. You can obtain one by creating a project in the Google Cloud Console.

### License

This project is licensed under the MIT License. See [LICENSE.txt](LICENSE.txt) for details.