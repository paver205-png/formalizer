def evaluate(result):
    events = result.get("events", [])
    total = len(events)
    unknown = 0

    for ev in events:
        agent = ev.get("agent")
        # Считаем пропуски
        if agent is None or agent == "unknown":
            unknown += 1

    ratio = unknown / total if total > 0 else 0

    return {
        "total_events": total,
        "unknown_agents": unknown,
        "unknown_ratio": round(ratio, 3)
    }