"""Connected components of directed track pairs sharing a recording in either role."""

from collections import defaultdict


def recording_components(pairs, groups):
    """Return original edge indices, preserving multiple edges and reversed roles."""
    incident = defaultdict(list)
    edges = [(groups[a], groups[b]) for a, b in pairs]
    for index, (a, b) in enumerate(edges):
        incident[a].append(index)
        incident[b].append(index)
    components = []
    for a, _ in edges:
        if a not in incident:
            continue
        pending = [a]
        members = set()
        while pending:
            for index in incident.pop(pending.pop(), ()):
                if index not in members:
                    members.add(index)
                    pending.extend(edges[index])
        components.append(sorted(members))
    return components
