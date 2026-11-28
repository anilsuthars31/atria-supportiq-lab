def score_backlog(items):
    scored = []
    for item in items:
        effort = item.get("effort", 0)
        if effort <= 0:
            continue
        score = round(item["value"] / effort, 2)
        scored.append((item["id"], score))
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return scored


def validate_user_story(story):
    if not isinstance(story, str):
        return False
    text = story.strip()
    if not text.startswith("As a "):
        return False
    rest = text[len("As a "):]
    if ", I want " not in rest:
        return False
    role, after_role = rest.split(", I want ", 1)
    if ", so that " not in after_role:
        return False
    goal, benefit = after_role.split(", so that ", 1)
    return bool(role.strip()) and bool(goal.strip()) and bool(benefit.strip())
