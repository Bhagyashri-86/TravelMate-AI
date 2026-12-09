
from urllib.parse import quote_plus

from tools.demo_catlog import load_catalog


def find_hotels(destination, days, travellers, preference):

    selected = []
    key = destination.lower()

    catalog = load_catalog()

    for item in catalog.get("hotels", []):

        hotel_destination = item["destination"].lower()

        if (
            hotel_destination not in key
            and key not in hotel_destination
        ):
            continue

        # Correct price key
        price = item["price_per_night_inr"]

        # Budget filtering
        if preference == "Budget" and price > 3000:
            continue

        # Mid-range filtering
        if (
            preference == "Mid-range"
            and not 2000 <= price <= 6000
        ):
            continue

        # Premium filtering
        if preference == "Premium" and price < 6000:
            continue

        hotel = dict(item)

        hotel["estimated_total_inr"] = price * days

        # Google hotel search link
        hotel["search_url"] = (
            "https://www.google.com/search?q="
            + quote_plus(
                hotel["name"]
                + " "
                + destination
                + " hotel booking"
            )
        )

        selected.append(hotel)

    return sorted(
        selected,
        key=lambda x: (
            x["price_per_night_inr"],
            -x["rating"]
        )
    )[:5]
