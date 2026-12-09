
from tools.osm_places import (
    geocode_destination,
    search_tourist_places
)


def research_destination(destination):

    location = geocode_destination(destination)

    # If destination is not found
    if not location:

        return {
            "found": False,
            "display_name": destination,
            "places": [],
            "map_url": (
                "https://www.openstreetmap.org/search?query="
                + destination.replace(" ", "%20")
            )
        }

    # Search tourist places
    places = search_tourist_places(
        location["lat"],
        location["lon"]
    )

    lat = location["lat"]
    lon = location["lon"]

    # Return destination information
    return {
        **location,
        "found": True,
        "places": places,
        "map_url": (
            f"https://www.openstreetmap.org/"
            f"?mlat={lat}&mlon={lon}"
            f"#map=13/{lat}/{lon}"
        )
    }
