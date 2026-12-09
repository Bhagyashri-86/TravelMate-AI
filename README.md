# TravelMate AI

TravelMate AI is a Python-based travel planning application built with Streamlit and AI.

## Features
- AI-powered travel planning
- Destination information
- Weather information
- Hotel recommendations
- Activity recommendations
- Budget planning
- Travel itinerary generation
- Travel preparation guidelines

## Technologies Used
- Python
- Streamlit
- Groq API
- Pandas
- Requests
- OpenStreetMap
- Open-Meteo API

## Project Structure
- app.py: Streamlit application
- agents/: Travel planning agents
- services/: External API services
- tools/: Helper functions
- data/: Demo hotel and activity catalogue

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file and add:

   GROQ_API_KEY=your_groq_api_key
   GROQ_MODEL=openai/gpt-oss-20b

5. Run the application:

   python -m streamlit run app.py

## Note
Hotel and activity recommendations use a sample demo catalogue. They are not live booking offers.
