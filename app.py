
import json
from datetime import date, timedelta

import streamlit as st
from agents.orchestrator import create_travel_plan


# PAGE CONFIGURATION
st.set_page_config(
    page_title="TravelMate AI",
    page_icon="🧭",
    layout="wide"
)


# HEADER
st.title("🧭 TravelMate AI")
st.caption(
    "Agentic Travel Planner | Groq + OpenStreetMap + Open-Meteo"
)


# SIDEBAR
with st.sidebar:

    st.header("Trip Requirements")

    destination = st.text_input(
        "Destination",
        "Goa, India"
    )

    start_date = st.date_input(
        "Start Date",
        date.today() + timedelta(days=7),
        min_value=date.today()
    )

    duration = st.slider(
        "Duration (Days)",
        1, 14, 4
    )

    travellers = st.number_input(
        "Number of Travellers",
        min_value=1,
        max_value=20,
        value=2
    )

    budget = st.number_input(
        "Total Budget (₹)",
        min_value=1000,
        max_value=1000000,
        value=25000,
        step=1000
    )

    interests = st.multiselect(
        "Travel Interests",
        [
            "Beaches",
            "Adventure",
            "Nature",
            "History",
            "Culture",
            "Food",
            "Shopping",
            "Family-friendly",
            "Relaxation"
        ],
        default=[
            "Beaches",
            "History",
            "Food"
        ]
    )

    hotel_preference = st.selectbox(
        "Hotel Preference",
        ["Any", "Budget", "Mid-range", "Premium"]
    )

    food = st.selectbox(
        "Food Preference",
        [
            "No preference",
            "Vegetarian",
            "Vegan",
            "Non-vegetarian"
        ]
    )

    restrictions = st.text_area(
        "Restrictions / Special Requirements",
        "Avoid strenuous activities; prefer family-friendly places."
    )

    generate = st.button(
        "Build My Travel Plan",
        type="primary",
        use_container_width=True
    )


# INFORMATION
st.info(
    "Tourist places and weather may be live API results. "
    "Hotels and activities are sample catalogue records, "
    "not live offers."
)


# GENERATE TRAVEL PLAN
if generate:

    if not destination.strip():
        st.error("Enter a destination first.")
        st.stop()

    request_data = {
        "destination": destination.strip(),
        "start_date": start_date.isoformat(),
        "duration_days": int(duration),
        "travellers": int(travellers),
        "budget_inr": int(budget),
        "interests": interests,
        "hotel_preference": hotel_preference,
        "food_preference": food,
        "restrictions": restrictions.strip()
    }

    try:
        with st.spinner(
            "Agents are researching and preparing your trip..."
        ):

            result = create_travel_plan(request_data)

            st.session_state["result"] = result
            st.session_state["request"] = request_data

    except Exception as e:
        st.error(f"Unable to generate travel plan: {e}")


# DISPLAY RESULTS
if "result" in st.session_state:

    result = st.session_state["result"]
    req = st.session_state["request"]

    st.divider()
    st.header("Your Travel Research")

    # WARNINGS
    for warning in result.get("warnings", []):
        st.warning(warning)

    # SUMMARY
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Destination",
        req["destination"]
    )

    col2.metric(
        "Travellers",
        req["travellers"]
    )

    col3.metric(
        "Budget",
        f"₹{req['budget_inr']:,}"
    )

    # MAP
    destination_data = result.get("destination", {})
    map_url = destination_data.get("map_url")

    if map_url:
        st.link_button(
            "Open Destination Map",
            map_url
        )

    # WEATHER
    st.subheader("1. Weather Snapshot")

    weather = result.get("weather", {})

    st.write(
        weather.get("summary")
        or "Forecast unavailable for selected dates."
    )

    # TOURIST PLACES
    st.subheader("2. Tourist Places Found")

    places = result.get("places", [])

    if places:

        for place in places[:12]:

            with st.container(border=True):

                st.markdown(
                    f"**{place.get('name', 'Unknown Place')}** — "
                    f"{place.get('category', 'Attraction')}"
                )

                if place.get("address"):
                    st.caption(place["address"])

                if place.get("map_url"):
                    st.markdown(
                        f"[View Map]({place['map_url']})"
                    )

    else:
        st.info(
            "No places returned. Try another destination or retry later."
        )

    # HOTEL COMPARISON
    st.subheader("3. Hotel Comparison — DEMO DATA")

    st.warning(
        "Hotel names and prices below are illustrative sample data, "
        "not live availability or quotes."
    )

    for hotel in result.get("hotels", []):

        with st.container(border=True):

            st.markdown(
                f"**{hotel.get('name', 'Hotel')}** | "
                f"{hotel.get('area', 'Area unavailable')} | "
                f"Rating {hotel.get('rating', 'N/A')}"
            )

            st.write(
                f"Approx/night ₹{hotel.get('price_per_night_inr', 0):,} "
                f"• Estimated stay ₹{hotel.get('estimated_total_inr', 0):,}"
            )

            if hotel.get("search_url"):
                st.markdown(
                    f"[Search Provider Options]({hotel['search_url']})"
                )

    # ACTIVITIES
    st.subheader("4. Activities and Guide Ideas — DEMO DATA")

    activities = result.get("activities", [])

    if activities:

        for activity in activities:

            st.markdown(
                f"- **{activity.get('name', 'Activity')}** — "
                f"approx ₹{activity.get('price_per_person_inr', 0):,}/person. "
                f"{activity.get('description', '')}"
            )

            if activity.get("search_url"):
                st.markdown(
                    f"[Search Options]({activity['search_url']})"
                )

    else:
        st.info("No activities available.")

    # BUDGET
    st.subheader("5. Budget Estimate")

    budget_data = result.get("budget", {})

    if budget_data:

        st.dataframe(
            [
                {
                    "Expense": key,
                    "Estimated Amount (₹)": value
                }
                for key, value in budget_data.items()
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Budget estimate unavailable.")

    st.caption(
        "Planning estimate only; verify actual transport, "
        "meals, taxes and provider prices."
    )

    # ITINERARY
    st.subheader("6. Day-wise AI Itinerary")

    st.markdown(
        result.get(
            "itinerary",
            "Itinerary unavailable."
        )
    )

    # GUIDELINES
    st.subheader("7. Travel Guidelines")

    st.markdown(
        result.get(
            "guidelines",
            "Verify official rules before travel."
        )
    )

    # BOOKING CHECKLIST
    st.subheader("8. Booking Checklist")

    checklist = [
        "Confirm exact dates and number of guests.",
        "Confirm room type and final price.",
        "Read cancellation and refund policies.",
        "Verify tour operator identity.",
        "Check official government travel advisories.",
        "Complete booking only on verified provider websites."
    ]

    for index, item in enumerate(checklist):
        st.checkbox(
            item,
            key=f"checklist_{index}"
        )

    # DOWNLOAD REPORT
    st.subheader("9. Download Travel Report")

    report = [
        "# TravelMate AI - Travel Plan",
        "",
        "## Trip Request",
        "```json",
        json.dumps(req, indent=2, ensure_ascii=False),
        "```",
        "",
        "## Weather",
        weather.get("summary", "Unavailable"),
        "",
        "## Tourist Places"
    ]

    for place in places:
        report.append(
            f"- {place.get('name', 'Unknown')} - "
            f"{place.get('category', 'Attraction')}"
        )

    report.extend(["", "## Hotels"])

    for hotel in result.get("hotels", []):
        report.append(
            f"- {hotel.get('name', 'Hotel')} - "
            f"₹{hotel.get('price_per_night_inr', 0)}/night"
        )

    report.extend(["", "## Activities"])

    for activity in activities:
        report.append(
            f"- {activity.get('name', 'Activity')}"
        )

    report.extend(["", "## Budget Estimate"])

    for key, value in budget_data.items():
        report.append(f"- {key}: ₹{value}")

    report.extend([
        "",
        "## Day-wise Itinerary",
        result.get("itinerary", "Unavailable"),
        "",
        "## Travel Guidelines",
        result.get("guidelines", "Unavailable"),
        "",
        "---",
        "Generated by TravelMate AI."
    ])

    export = "\n".join(report)

    st.download_button(
        label="📥 Download Travel Plan",
        data=export,
        file_name="TravelMate_Travel_Plan.md",
        mime="text/markdown",
        use_container_width=True
    )
