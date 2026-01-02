from app.state import GraphState

def router(state: GraphState):
    route = state.get("route", "").lower()

    print("🧭 Router state:", state)
    print("➡️ Domain decided:", route)

    if route in ["cardiology", "pediatrics", "dermatology"]:
        return route

    return "web"
