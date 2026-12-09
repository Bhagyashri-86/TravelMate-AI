def validate_request(req):
    required=[
        "destination",
        "start_date",
        "duration_days",
        "travellers",
        "budget_inr"
    ]

    misssing=[
        key for key in required
        if not req.get(key)
    ]
    if misssing:
        raise ValueError(
            "Missing:"+",".join(misssing)
        )
    if (
        req["duration_days"]<1
        or req["travellers"]<1
        or req["budget_inr"] <= 0
     
    ):
        raise ValueError(
          "Duration ,travellers and budget must be positive"
        )
    return req