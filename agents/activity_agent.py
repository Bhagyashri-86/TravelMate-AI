
from urllib.parse import quote_plus

from tools.demo_catlog import load_catalog


def find_activities(destination, interests):

    key = destination.lower()

    output = []

    catalog = load_catalog()

    for item in catalog.get("activities", []):

        activity_destination = item["destination"].lower()

        if (
            activity_destination in key
            or key in activity_destination
        ):

            activity = dict(item)

            activity["search_url"] = (
                "https://www.google.com/search?q="
                + quote_plus(
                    activity["name"]
                    + " "
                    + destination
                    + " tour"
                )
            )

            output.append(activity)

    # Sort activities based on selected interests
    if interests:

        output.sort(
            key=lambda x: 0 if any(
                interest.lower() in [
                    tag.lower() for tag in x.get("tags", [])
                ]
                for interest in interests
            ) else 1
        )

    return output[:8]
