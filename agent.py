import re

from tools import (
    get_tower_status,
    get_all_towers,
    find_weak_towers,
    find_down_towers,
    get_network_health

)


from ontology import (
    RULES,
    get_tower_relationship,
    find_towers_by_location,
    find_towers_by_status,
    find_towers_by_location_and_status
)
# AGENT

def network_agent(user_request):
    print("\nAgent started...")
    print("User request:", user_request)

    request = user_request.lower()

    # Extract tower ID
    match = re.search(r"tx-\d+", request)
    cities = ["austin", "dallas", "houston", "chicago"]

    city = next(
        (name for name in cities if name in request),
        None
    )

    statuses = ["operational", "warning", "down"]
    
    search_status = next(
        (status for status in statuses if status in request),
        None
    )

    multi_condition = city is not None and search_status is not None

    if multi_condition:
            print("\nDecision:")
            print("Location detected:", city.title())
            print("Status detected:", search_status.title())
            print("Reason: Both location and status conditions were found.")

            print("Tool selected: find_towers_by_location_and_status")
            result = find_towers_by_location_and_status(city, search_status)


    elif city and (
        "which tower" in request
        or "tower in" in request
        or "belongs to" in request
    ):
        
        print("Tool selected: find_towers_by_location")
        result = find_towers_by_location(city)
    elif search_status and (
        "which tower" in request
        or "find towers" in request
        or "towers with" in request
    ):
        print("Tool selected: find_towers_by_status")
        result = find_towers_by_status(search_status)

    elif "weak" in request or "low signal" in request:
        print("Tool selected: find_weak_towers")
        result = find_weak_towers()

    elif "down" in request or "failed" in request:
        print("Tool selected: find_down_towers")
        result = find_down_towers()

    elif "all" in request or "every tower" in request:
        print("Tool selected: get_all_towers")
        result = get_all_towers()

    elif "health" in request or "summary" in request:
        print("Tool selected: get_network_health")
        result = get_network_health()

    elif "status" in request or "check" in request:
        if match:
            tower_id = match.group().upper()
            print("Tool selected: get_tower_status")
            result = get_tower_status(tower_id)

            if result is None:
                result = f"Tower {tower_id} not found. Please check the tower ID."
        else:
            result = "Please specify a tower ID, such as TX-101."

    else:
        result = "Sorry, I couldn't understand your request."


    print("\nAgent Response:")
    if isinstance(result, dict) and "error" in result:
        print("API Error: Unable to connect to the Network Monitoring API.")
        print("Details:", result["error"])
        return result

    # Network health summary
    if isinstance(result, dict) and "total_towers" in result:
        print("\nNetwork Health Summary")
        print("----------------------")
        print("Total Towers:", result["total_towers"])
        print("Operational Towers:", result["operational_towers"])
        print("Down Towers:", result["down_towers"])
        print("Weak Signal Towers:", result["weak_signal_towers"])

    # Individual tower
    elif isinstance(result, dict) and "status" in result:
        print("Location:", result["location"])
        print("Status:", result["status"])
        print("Signal:", str(result["signal"]) + "%")
        relationship = get_tower_relationship(tower_id)

        if relationship:
            print("Ontology Relationship:")
            print("Belongs to:", relationship["location"])
            print("Has status:", relationship["status"])
            print("Required action:", relationship["action"])

    # Multiple towers
    elif isinstance(result, dict) and result and all(
        isinstance(data, dict) and "status" in data
        for data in result.values()
    ):
        for tower_id, data in result.items():
            print(f"\nTower ID: {tower_id}")
            print("Location:", data["location"])
            print("Status:", data["status"])
            print("Signal:", str(data["signal"]) + "%")
            print("Action:", RULES.get(data["status"], "Status unknown"))

    
    # Location-based search results
    elif isinstance(result, dict) and result and all(
        isinstance(data, dict) and "belongs_to" in data
        for data in result.values()
    ):
        if search_status:
            print("\nStatus Search Results")
        else:
            print("\nLocation Search Results")
        print("-----------------------")

        for tower_id, data in result.items():
            status = data["has_status"]

            print("Tower ID:", tower_id)
            print("Location:", data["belongs_to"])
            print("Status:", status)
            print("Action:", RULES.get(status, "Status unknown"))


    else:
        print(result)
    return result
