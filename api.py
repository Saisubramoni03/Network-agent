
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import network_agent

app = FastAPI(title="Network Monitoring API")

towers = {
    "TX-101": {
        "location": "Austin",
        "status": "Operational",
        "signal": 95
    },
    "TX-102": {
        "location": "Dallas",
        "status": "Down",
        "signal": 0
    },
    "TX-103": {
        "location": "Houston",
        "status": "Warning",
        "signal": 35
    },
    "TX-104": {
        "location": "Chicago",
        "status": "Operational",
        "signal": 40
    }
}

# Get all towers
@app.get("/towers")
def get_all_towers():
    return towers


# Get weak towers
@app.get("/towers/weak")
def get_weak_towers():
    return {
        tower_id: data
        for tower_id, data in towers.items()
        if data["signal"] < 50
    }


# Get down towers
@app.get("/towers/down")
def get_down_towers():
    return {
        tower_id: data
        for tower_id, data in towers.items()
        if data["status"] == "Down"
    }


# Get individual tower
@app.get("/towers/{tower_id}")
def get_tower(tower_id: str):
    tower = towers.get(tower_id.upper())

    if tower is None:
        raise HTTPException(
            status_code=404,
            detail="Tower not found"
        )

    return {
        "tower_id": tower_id.upper(),
        **tower
    }

# API 5: Network health summary
@app.get("/network/health")
def get_network_health():

    total_towers = len(towers)

    operational = sum(
        1 for data in towers.values()
        if data["status"] == "Operational"
    )

    down = sum(
        1 for data in towers.values()
        if data["status"] == "Down"
    )

    weak_signal = sum(
        1 for data in towers.values()
        if data["signal"] < 50
    )

    return {
        "total_towers": total_towers,
        "operational_towers": operational,
        "down_towers": down,
        "weak_signal_towers": weak_signal
    }


# Request model for the agent
class AgentRequest(BaseModel):
    query: str


# Agent API endpoint
@app.post("/agent/query")
def query_agent(request: AgentRequest):
    result = network_agent(request.query)
    return {
        "user_query": request.query,
        "agent_response": result
    }


