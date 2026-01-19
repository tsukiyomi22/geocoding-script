import requests
from geopy.geocoders import Nominatim
from geopy.exceptions import GeocoderTimedOut

class AddressToCoordinates:
    """
    A class to convert addresses to coordinates.

    Attributes:
        geolocator (Nominatim): The geolocator object.
    """

    def __init__(self):
        self.geolocator = Nominatim(user_agent="address_to_coordinates")

    def _get_coordinates(self, address: str) -> tuple:
        """
        Get the coordinates of an address.

        Args:
            address (str): The address to get coordinates for.

        Returns:
            tuple: A tuple containing the latitude and longitude.
        """
        try:
            location = self.geolocator.geocode(address)
            if location is None:
                raise GeocoderTimedOut
            return location.latitude, location.longitude
        except GeocoderTimedOut as e:
            print(f"Geocoding timed out: {e}")
            return None

    def convert_address(self, address: str) -> tuple:
        """
        Convert an address to coordinates.

        Args:
            address (str): The address to convert.

        Returns:
            tuple: A tuple containing the latitude and longitude.
        """
        try:
            return self._get_coordinates(address)
        except Exception as e:
            print(f"Error converting address: {e}")
            return None


def main():
    if __name__ == "__main__":
        # Example usage
        address_to_coordinates = AddressToCoordinates()
        address = "1600 Amphitheatre Parkway, Mountain View, CA"
        coordinates = address_to_coordinates.convert_address(address)
        if coordinates:
            print(f"Latitude: {coordinates[0]}, Longitude: {coordinates[1]}")


if __name__ == "__main__":
    main()