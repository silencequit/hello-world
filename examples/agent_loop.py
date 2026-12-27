"""A tiny example of an agent loop: perceive, plan, act, verify.

This is a learning demo with no external dependencies. It simulates
an agent working through a short list of goals one step at a time.
"""


def perceive(state):
    """Look at the current state and report what is left to do."""
    remaining = [goal for goal in state["goals"] if goal not in state["done"]]
    return remaining


def plan(remaining):
    """Pick the next goal to work on."""
    return remaining[0] if remaining else None


def act(state, goal):
    """Pretend to carry out one goal."""
    print(f"Working on: {goal}")
    state["done"].append(goal)


def verify(state, goal):
    """Check that the goal really got done."""
    ok = goal in state["done"]
    print(f"Verified: {goal} -> {'ok' if ok else 'failed'}")
    return ok


def main():
    state = {
        "goals": ["open the page", "find the button", "click it", "check the result"],
        "done": [],
    }

    while True:
        remaining = perceive(state)
        goal = plan(remaining)
        if goal is None:
            break
        act(state, goal)
        if not verify(state, goal):
            print("Something went wrong, stopping.")
            return

    print("All goals completed.")


if __name__ == "__main__":
    main()
