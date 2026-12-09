
def estimate_budget(req, hotels, activities):

    people = req["travellers"]
    days = req["duration_days"]
    budget = req["budget_inr"]

    # Hotel cost
    hotel = (
        hotels[0]["estimated_total_inr"]
        if hotels else 0
    )

    # Activity cost for first two activities
    activity = sum(
        item["price_per_person_inr"]
        for item in activities[:2]
    ) * people

    # Food estimate
    food = 700 * people * days

    # Local transport estimate
    local_transport = 500 * people * days

    result = {
        "Hotel (demo estimate)": hotel,
        "Activities (demo estimate)": activity,
        "Food (estimate)": food,
        "Local transport (estimate)": local_transport
    }

    # Calculate total estimated expenses
    result["Estimated subtotal"] = sum(
        result.values()
    )

    # Calculate remaining budget
    result["Remaining / over budget"] = (
        budget - result["Estimated subtotal"]
    )

    return result
