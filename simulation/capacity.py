"""Enumerate two charging requests at a station with 12 kW available."""

from itertools import permutations

CAPACITY_KW = 60
INITIAL_KW = 24 + 24
REQUEST_KW = 20


def event_orders():
    """Each driver must read before committing their own allocation."""
    for order in permutations(("read-A", "commit-A", "read-B", "commit-B")):
        if all(order.index(f"read-{d}") < order.index(f"commit-{d}") for d in "AB"):
            yield order


def final_load(order, *, atomic, initial_kw=INITIAL_KW):
    """Model a fixed capacity and two starts, with no releases during the run."""
    if not 0 <= initial_kw <= CAPACITY_KW:
        raise ValueError("Initial power must be within station capacity")
    used = initial_kw
    proposals = {}
    for event in order:
        action, driver = event.split("-")
        if action == "read":
            proposals[driver] = min(REQUEST_KW, CAPACITY_KW - used)
        else:
            grant = proposals[driver]
            if atomic:
                # The recheck and update are a single event in this model.
                grant = min(grant, CAPACITY_KW - used)
            used += grant
    return used


def main():
    print("Event order                                  Earlier read   Atomic")
    rows = list(event_orders())
    violations = [0, 0]
    for order in rows:
        earlier = final_load(order, atomic=False)
        atomic = final_load(order, atomic=True)
        violations[0] += earlier > CAPACITY_KW
        violations[1] += atomic > CAPACITY_KW
        print(f"{' -> '.join(order):44} {earlier:8} kW {atomic:5} kW")
    print(f"Capacity violations: {violations[0]}/{len(rows)} with earlier reads, "
          f"{violations[1]}/{len(rows)} with atomic allocation.")


if __name__ == "__main__":
    main()
