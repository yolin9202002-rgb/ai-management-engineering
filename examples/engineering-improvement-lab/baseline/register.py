from datetime import date
import re

EQUIPMENT_IDS = frozenset({"EQ-ORBIT", "EQ-NOVA"})
FIELDS = {"event_id", "equipment_id", "completed_on"}


def validate_event(event):
    if not isinstance(event, dict) or set(event) != FIELDS:
        raise ValueError("invalid_event")
    if not isinstance(event["event_id"], str) or not event["event_id"].strip():
        raise ValueError("invalid_event")
    if not isinstance(event["equipment_id"], str) or event["equipment_id"] not in EQUIPMENT_IDS:
        raise ValueError("invalid_event")
    value = event["completed_on"]
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("invalid_event")
    try:
        date.fromisoformat(value)
    except ValueError:
        raise ValueError("invalid_event") from None


def validate_register(register):
    if not isinstance(register, list):
        raise ValueError("invalid_register")
    seen = set()
    for event in register:
        try:
            validate_event(event)
        except ValueError:
            raise ValueError("invalid_register") from None
        if event["event_id"] in seen:
            raise ValueError("invalid_register")
        seen.add(event["event_id"])


def scheduled(events, register, *, in_window):
    validate_register(register)
    if not isinstance(events, list):
        raise ValueError("invalid_batch")
    result = [event.copy() for event in register]
    seen = {event["event_id"]: event for event in result}
    added = duplicates = 0
    for event in events:
        validate_event(event)
        previous = seen.get(event["event_id"])
        if previous is not None:
            if previous != event:
                raise ValueError("event_conflict")
            duplicates += 1
        else:
            new_event = event.copy()
            result.append(new_event)
            seen[new_event["event_id"]] = new_event
            added += 1
    return result, {"added": added, "duplicates": duplicates}


def manual(events, register, *, in_window):
    if not in_window:
        raise ValueError("outside_schedule")
    validate_register(register)
    if not isinstance(events, list):
        raise ValueError("invalid_batch")
    result = [event.copy() for event in register]
    seen = {event["event_id"]: event for event in result}
    added = duplicates = 0
    for event in events:
        validate_event(event)
        previous = seen.get(event["event_id"])
        if previous is not None:
            if previous != event:
                raise ValueError("event_conflict")
            duplicates += 1
        else:
            new_event = event.copy()
            result.append(new_event)
            seen[new_event["event_id"]] = new_event
            added += 1
    return result, {"added": added, "duplicates": duplicates}
