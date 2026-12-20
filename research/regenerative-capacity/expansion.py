"""An explicit path from one repeatable cycle to another, with paid storage."""
from fractions import Fraction as F
from renewal import cycle, local, MAX_BATCH, minimal

FEES = (F(0), F(1, 90), F(1, 24), F(1, 16), F(1, 10), F(1, 6))
RULES = ("stay", "expand", "improve")
UPGRADE = 4  # three cells at one each, plus one actual unit put into store A


def fee(q, price):
    return price * (sum(minimal(q).full)-4)


def sustainable(q, price):
    """Mean after the recurring bill, for the supplied repeatable routine."""
    return F(sum(step[3] for step in cycle(q)), q) - fee(q, price)


def history(seed, price, rule, rounds=240):
    if price < 0 or rule not in RULES or rounds < 1:
        raise ValueError("Invalid history")
    q = seed
    state = q+1, 2
    savings = paid = F(0)
    gross = renewals = gifts = exported = construction = 0
    initial = sum(state)
    for t in range(1, rounds+1):
        previous = q
        a, b = local(state, q)
        state, work = minimal(q).step(state, (a, b))
        gross += 3*(a+b) - int(a > 0) - int(b > 0)
        renewals += 2
        gifts += a+b
        exported += work
        savings += work
        due = fee(q, price)
        event = "running"
        if savings < due:
            event = "unpaid"
        else:
            savings -= due
            paid += due
            if (state == (q+1, 2) and savings >= UPGRADE and q < MAX_BATCH
                    and (rule == "expand" or (rule == "improve" and
                         sustainable(q+1, price) > sustainable(q, price)))):
                savings -= UPGRADE
                construction += UPGRADE-1
                q += 1
                state = state[0]+1, state[1]
                event = "upgraded"
        # Moving a unit from the account to A's new cell is internal.
        assert initial + gross == sum(state)+savings+renewals+gifts+paid+construction
        assert savings >= 0 and min(state) > 0
        yield dict(seed=seed, price=price, rule=rule, round=t, event=event,
                   previous=previous, q=q, x=state[0], y=state[1], a=a, b=b,
                   harvest=gross, replacement=renewals, effort=gifts,
                   exported=exported, fees_paid=paid, cells_bought=construction,
                   savings=savings, unpaid_bill=due if event == "unpaid" else 0)
        if event == "unpaid":
            return


def summaries():
    for seed in (1, 2):
        for price in FEES:
            for rule in RULES:
                path = list(history(seed, price, rule))
                final = path[-1]
                q = final["q"]
                net = sustainable(q, price)
                # The last phase may have bills before the next harvest.
                # Check that they can be paid, then a nonnegative cycle suffices.
                safe = final["event"] != "unpaid" and net >= 0
                state = final["x"], final["y"]
                cash = final["savings"]
                for _ in range(q):
                    state, w = minimal(q).step(state, local(state, q))
                    cash += w - fee(q, price)
                    safe = safe and cash >= 0
                upgrades = " ".join(str(s["round"]) for s in path if s["event"] == "upgraded")
                yield dict(final, upgrade_rounds=upgrades, final_net_rate=net,
                           sustainable_if_frozen=int(safe))
