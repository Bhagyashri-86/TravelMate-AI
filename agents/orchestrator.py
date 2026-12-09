
from agents.destination_agent import research_destination
from agents.hotel_agent import find_hotels
from agents.activity_agent import find_activities
from agents.budget_agent import estimate_budget
from agents.itinerary_agent import create_itinerary
from agents.requirement_agent import validate_request
from tools.weather_tool import get_weather

from agents.guidelines_agent import create_guidelines


def create_travel_plan(req):

    # Validate travel requirements
    req = validate_request(req)

    warnings = []

    # 1. Destination Agent
    destination = research_destination(
        req["destination"]
    )

    if not destination.get("found"):
        warnings.append(
            "Destination geocoding failed. "
            "Live place search may be incomplete."
        )

    # 2. Weather Agent
    if destination.get("found"):
        weather = get_weather(
            destination["lat"],
            destination["lon"],
            req["start_date"],
            req["duration_days"]
        )
    else:
        weather = {}

    if not weather.get("summary"):
        warnings.append(
            "Weather forecast unavailable for selected dates."
        )

    # 3. Hotel Agent
    hotels = find_hotels(
        req["destination"],
        req["duration_days"],
        req["travellers"],
        req["hotel_preference"]
    )

    if not hotels:
        warnings.append(
            "No hotel matches in the local demo catalogue. "
            "This is not a live hotel search."
        )

    # 4. Activity Agent
    activities = find_activities(
        req["destination"],
        req.get("interests", [])
    )

    # 5. Budget Agent
    budget = estimate_budget(
        req,
        hotels,
        activities
    )

    # 6. Itinerary and Guidelines Agents
    try:

        itinerary = create_itinerary(
            req,
            destination.get("places", []),
            hotels,
            activities,
            weather,
            budget
        )

        guidelines = create_guidelines(
            req,
            weather
        )

    except Exception as exc:

        warnings.append(
            f"Groq generation error: {exc}"
        )

        itinerary = (
            "AI itinerary unavailable. "
            "Use discovered places to plan manually "
            "and verify details with official providers."
        )

        guidelines = (
            "Verify weather, official travel rules, "
            "safety advisories, permits and cancellation "
            "terms before travelling."
        )

    # 7. Final Output
    return {
        "destination": destination,
        "weather": weather,
        "places": destination.get("places", []),
        "hotels": hotels,
        "activities": activities,
        "budget": budget,
        "itinerary": itinerary,
        "guidelines": guidelines,
        "warnings": warnings
    }
