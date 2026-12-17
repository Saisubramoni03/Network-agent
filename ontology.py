
# Telecom Ontology

# 1. Entities
ENTITIES = {
    "Tower": {
        "attributes": [
            "tower_id",
            "location",
            "status",
            "signal"
        ]
    },
    "Location": {
        "attributes": [
            "city"
        ]
    },
    "NetworkStatus": {
        "values": [
            "Operational",
            "Warning",
            "Down"
        ]
    }
}

# 2. Relationships
RELATIONSHIPS = {
    "Tower": {
        "belongs_to": "Location",
        "has_status": "NetworkStatus"
    }
}

# 3. Actual tower relationships
TOWER_RELATIONSHIPS = {
    "TX-101": {
        "belongs_to": "Austin",
        "has_status": "Operational"
    },
    "TX-102": {
        "belongs_to": "Dallas",
        "has_status": "Down"
    },
    "TX-103": {
        "belongs_to": "Houston",
        "has_status": "Warning"
    },
    "TX-104": {
        "belongs_to": "Chicago",
        "has_status": "Operational"
    }
}


# 4. Business rules
RULES = {
    "Down": "Immediate attention required",
    "Warning": "Monitor network performance",
    "Operational": "No action required"
}


# 5. Retrieve tower relationships
def get_tower_relationship(tower_id):
    relationship = TOWER_RELATIONSHIPS.get(tower_id.upper())

    if relationship is None:
        return None

    return {
        "tower_id": tower_id.upper(),
        "location": relationship["belongs_to"],
        "status": relationship["has_status"],
        "action": RULES.get(
            relationship["has_status"],
            "Status unknown"
        )
    }


# 6. Find towers by location

def find_towers_by_location(city):
    matching_towers = {}

    for tower_id, relationship in TOWER_RELATIONSHIPS.items():
        if relationship["belongs_to"].lower() == city.lower():
            matching_towers[tower_id] = relationship

    if not matching_towers:
        return f"No towers found in {city.title()}."

    return matching_towers



# 7. Find towers by network status

def find_towers_by_status(status):
    matching_towers = {}

    for tower_id, relationship in TOWER_RELATIONSHIPS.items():
        if relationship["has_status"].lower() == status.lower():
            matching_towers[tower_id] = relationship

    if not matching_towers:
        return f"No towers found with {status.title()} status."

    return matching_towers


# 8. Find towers using location and status
def find_towers_by_location_and_status(city, status):
    matching_towers = {}

    for tower_id, relationship in TOWER_RELATIONSHIPS.items():
        if (
            relationship["belongs_to"].lower() == city.lower()
            and relationship["has_status"].lower() == status.lower()
        ):
            matching_towers[tower_id] = relationship

    return matching_towers
