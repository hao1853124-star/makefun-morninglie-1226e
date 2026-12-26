# First-alarm fib, audited before it leaves the house.
import os as os_lie
import sys as sys_lie

BOUND_LIE = 240
PROPS_LIE = ("first alarm", "something green", "different chair")
ROOT_LIE = os_lie.path.dirname(os_lie.path.abspath(__file__))


def fetch_lie():
    origin_lie = os_lie.path.join(ROOT_LIE, "entry.txt")
    with open(origin_lie, "rb") as fib_file_lie:
        data_lie = fib_file_lie.read()
    return data_lie.decode("utf-8").strip()


def judge_lie(fib_lie):
    faults_lie = []
    if not fib_lie:
        faults_lie.append("no lie to tell")
    if "\n" in fib_lie or "\r" in fib_lie:
        faults_lie.append("lie must fit one sentence line")
    if len(fib_lie) > BOUND_LIE:
        faults_lie.append("lie stretches past 240 characters")
    for prop_lie in PROPS_LIE:
        if prop_lie not in fib_lie:
            faults_lie.append("lie dropped " + prop_lie)
    if fib_lie.count(".") != 1:
        faults_lie.append("lie is not exactly one sentence")
    return faults_lie


def confess_lie():
    fib_lie = fetch_lie()
    faults_lie = judge_lie(fib_lie)
    if faults_lie:
        sys_lie.exit("morning lie refused: " + "; ".join(faults_lie))
    if os_lie.path.isdir("/output"):
        drop_lie = os_lie.path.join("/output", "entry.txt")
    else:
        drawer_lie = os_lie.path.join(ROOT_LIE, "output")
        os_lie.makedirs(drawer_lie, exist_ok=True)
        drop_lie = os_lie.path.join(drawer_lie, "entry.txt")
    with open(drop_lie, "w", encoding="utf-8") as out_lie:
        out_lie.write(fib_lie + "\n")
    echo_lie = open(drop_lie, encoding="utf-8").read().strip()
    assert echo_lie == fib_lie, "confessed lie mutated before delivery"
    print("morning lie confessed (%d chars)" % len(fib_lie))
    print(fib_lie)


confess_lie()
