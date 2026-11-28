def parse_requirement(line):
    text = line.strip()
    if not text or text.startswith("#"):
        return None
    for op in ("==", ">=", "<="):
        if op in text:
            name, version = text.split(op, 1)
            return (name.strip(), op, version.strip())
    return (text, "", "")


def find_unpinned(lines):
    unpinned = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, op, _ = parsed
        if op != "==":
            unpinned.append(name)
    return sorted(unpinned)


def resolve_versions(lines):
    pinned = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is None:
            continue
        name, op, version = parsed
        if op == "==":
            pinned.append((name, version))
    return sorted(pinned)
