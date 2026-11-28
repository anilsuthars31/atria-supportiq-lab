def is_valid(ticket, contract):
    for field in contract.get("required", []):
        if field not in ticket:
            return False
        val = ticket[field]
        if val is None or (isinstance(val, str) and val.strip() == ""):
            return False
    if "category" in contract and ticket.get("category") not in contract["category"]:
        return False
    if "priority" in contract and ticket.get("priority") not in contract["priority"]:
        return False
    return True


def validate_tickets(tickets, contract):
    valid_ids = []
    quarantined_ids = []
    for ticket in tickets:
        raw_id = ticket.get("id")
        has_id = raw_id is not None and (
            not isinstance(raw_id, str) or raw_id.strip() != ""
        )
        if not has_id:
            quarantined_ids.append("<no-id>")
        elif is_valid(ticket, contract):
            valid_ids.append(raw_id)
        else:
            quarantined_ids.append(raw_id)
    return (sorted(valid_ids), sorted(quarantined_ids))
