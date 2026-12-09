
from services.groq_service import generate_text


def create_guidelines(req, weather):

    system = """
    You are a professional travel assistant.
    Provide a practical and concise travel preparation checklist.
    Use the destination, weather, food preference and restrictions.
    Format the response using clear headings and bullet points.
    Do not invent official travel rules or safety information.
    """

    prompt = f"""
    Destination: {req['destination']}
    Start Date: {req['start_date']}
    Duration: {req['duration_days']} days
    Restrictions: {req.get('restrictions', '')}
    Food Preference: {req.get('food_preference', 'No preference')}
    Weather: {weather}

    Prepare concise travel guidelines.
    """

    return generate_text(system, prompt)

