
from services.groq_service import generate_text


def create_itinerary(
    req,
    places,
    hotels,
    activities,
    weather,
    budget
):

    # Prepare travel information
    context = {
        "request": req,
        "OSM_places": places[:12],
        "demo_hotels_not_live": hotels[:5],
        "demo_activities_not_live": activities[:8],
        "weather": weather,
        "budget_estimate": budget
    }

    system = """
    You are a careful travel planning agent.

    Create a practical day-wise itinerary in Markdown.

    Rules:
    1. Use only supplied tourist places.
    2. Do not invent hotel names.
    3. Do not invent live prices.
    4. Do not invent ratings or opening hours.
    5. Clearly label hotels and activities as demo data.
    6. Respect the user's budget.
    7. Respect the user's interests.
    8. Respect food preferences.
    9. Respect user restrictions.
    """

    prompt = (
        "Create the trip plan from this context:\n"
        + str(context)
    )

    return generate_text(
        system,
        prompt
    )
