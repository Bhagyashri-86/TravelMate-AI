
import requests

HEADERS = {
    "User-Agent": "TravelMateAIStudentProject/1.0 (travel planning application)",
    "Accept": "application/json"
}

# Nominatim geocoding
def geocode_destination(destination):
    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={
                "q": destination,
                "format": "jsonv2",
                "limit": 1
            },
            headers=HEADERS,
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        if not data:
            print(f"No geocoding results for: {destination}")
            return None

        item = data[0]

        return {
            "display_name": item.get("display_name", destination),
            "lat": float(item["lat"]),
            "lon": float(item["lon"])
        }

    except (requests.RequestException, ValueError, KeyError) as e:
        print(f"Geocoding error: {e}")
        return None


# OpenStreetMap tourist places
def search_tourist_places(lat, lon, radius=12000):

    query = f"""
    [out:json][timeout:30];

    (
        node["tourism"~"attraction|museum|viewpoint|zoo|theme_park"]
        (around:{radius},{lat},{lon});

        way["tourism"~"attraction|museum|viewpoint|zoo|theme_park"]
        (around:{radius},{lat},{lon});

        relation["tourism"~"attraction|museum|viewpoint|zoo|theme_park"]
        (around:{radius},{lat},{lon});

        node["historic"](around:{radius},{lat},{lon});

        way["historic"](around:{radius},{lat},{lon});

        relation["historic"](around:{radius},{lat},{lon});
    );

    out center tags 40;
    """

    # Alternative Overpass servers
    endpoints = [
        "https://overpass-api.de/api/interpreter",
        "https://overpass.kumi.systems/api/interpreter"
    ]

    for endpoint in endpoints:
        try:
            response = requests.post(
                endpoint,
                data={"data": query},
                headers=HEADERS,
                timeout=45
            )

            response.raise_for_status()

            elements = response.json().get("elements", [])

            places = []
            seen = set()

            for element in elements:
                tags = element.get("tags", {})
                name = tags.get("name")

                if not name:
                    continue

                center = element.get("center", {})

                place_lat = element.get("lat", center.get("lat"))
                place_lon = element.get("lon", center.get("lon"))

                if place_lat is None or place_lon is None:
                    continue

                unique_key = (
                    name.strip().lower(),
                    round(float(place_lat), 5),
                    round(float(place_lon), 5)
                )

                if unique_key in seen:
                    continue

                seen.add(unique_key)

                category = (
                    tags.get("tourism")
                    or tags.get("historic")
                    or "Attraction"
                )

                places.append({
                    "name": name,
                    "category": str(category).replace(
                        "_", " "
                    ).title(),
                    "address": (
                        tags.get("addr:full")
                        or tags.get("addr:city")
                        or ""
                    ),
                    "lat": float(place_lat),
                    "lon": float(place_lon),
                    "map_url": (
                        f"https://www.openstreetmap.org/"
                        f"?mlat={place_lat}&mlon={place_lon}"
                        f"#map=17/{place_lat}/{place_lon}"
                    )
                })

            print(f"Tourist places found: {len(places)}")
            return places[:30]

        except (requests.RequestException, ValueError, KeyError) as e:
            print(f"Overpass error ({endpoint}): {e}")
            continue

    print("All Overpass servers failed.")
    return []
