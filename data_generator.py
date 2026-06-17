import csv
import random
from datetime import date, timedelta

# Project params - Slightly offset for 'realism'
REQS_COUNT = 248 
TESTS_COUNT = 1192
EXECS_COUNT = 8240
DEFECTS_COUNT = 412

PROJS = ["Helios_v4", "Apollo_Gen2"]
MODS = ["Braking", "PwrMgmt", "Thermal", "CySec", "UX", "Sens_Fusion", "Diagnostics"]
TEAM = ["L. Miller", "J. Doe", "A. Chen", "K. Sato", "R. Wagner"]

def run_gen():
    start = date(2025, 1, 5)
    now = date(2026, 6, 17)
    
    # Reqs - Some 'Draft' or 'Obsolete' to show lifecycle
    reqs = []
    for i in range(REQS_COUNT):
        m = random.choice(MODS)
        s = "Yes" if (random.random() < 0.22 or m == "Braking") else "No"
        reqs.append({
            "id": f"REQ-{2100 + i}",
            "mod": m,
            "asil": s, # Renamed to 'asil' for authenticity
            "owner": random.choice(TEAM),
            "state": random.choices(["Approved", "Draft", "Obsolete"], weights=[85, 10, 5])[0]
        })

    # Tests - Orphan some reqs (no coverage)
    tests = []
    covered_req_ids = [r["id"] for r in reqs if random.random() > 0.08] # 8% gap
    for i in range(TEST_COUNT := TESTS_COUNT):
        rid = random.choice(covered_req_ids)
        tests.append({
            "tc_id": f"TC-{3200 + i}",
            "req_id": rid,
            "cat": random.choice(["Unit", "Integ", "HIL", "SIL"]),
            "pri": random.choice(["P1", "P2", "P3"]),
            "eng": random.choice(TEAM)
        })

    # Executions - Clustered around milestones
    execs = []
    milestones = {PROJS[0]: date(2026, 7, 10), PROJS[1]: date(2026, 9, 30)}
    
    for i in range(EXECS_COUNT):
        pj = random.choice(PROJS)
        ms = milestones[pj]
        total = (ms - start).days
        # Beta-like distribution: more at end
        offset = int(total * (random.random()**0.65))
        dt = start + timedelta(days=offset)
        
        # Artificial 'bad week' of hardware failures in Oct 2025
        hw_fail = (date(2025, 10, 1) <= dt <= date(2025, 10, 15))
        
        prog = offset / total
        fail_p = 0.40 * (1 - prog) + (0.35 if hw_fail else 0.04)
        res = "Fail" if random.random() < fail_p else "Pass"
        
        # Heterogeneous build naming
        b_num = f"{int(prog * 15)}.0.{random.randint(10, 99)}"
        if random.random() > 0.8: b_num += "_hotfix"
        
        test_case = random.choice(tests)
        execs.append({
            "exec_id": i + 50000,
            "tc_id": test_case["tc_id"],
            "date": dt.isoformat(),
            "res": res,
            "build": b_num,
            "proj": pj
        })

    # Defects - Lifecycle tracking
    defects = []
    failed_pool = [e for e in execs if e["res"] == "Fail"]
    for i in range(DEFECTS_COUNT):
        base = random.choice(failed_pool)
        c_dt = date.fromisoformat(base["date"])
        age = (now - c_dt).days
        
        st, cl = "Open", ""
        if age > 75: 
            st = "Closed"
            cl = (c_dt + timedelta(days=random.randint(4, 40))).isoformat()
        elif age > 20:
            st = random.choice(["InTriage", "Fixed", "Deferred"]) # Authentic statuses

        defects.append({
            "def_id": f"D-{9000 + i}",
            "linked_tc": base["tc_id"],
            "sev": random.choice(["CRIT", "MAJ", "MIN", "COSM"]), # Engineer shorthand
            "status": st,
            "created": c_dt.isoformat(),
            "closed": cl,
            "root": random.choice(["Logic", "IF_Mismatch", "HW_Limit", "Timing", "Race"])
        })

    # Dump
    tables = [
        ("Requirements.csv", reqs),
        ("TestCases.csv", tests),
        ("TestExecutions.csv", execs),
        ("Defects.csv", defects)
    ]
    for fn, data in tables:
        with open(fn, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
    print(f"Sync complete. {EXECS_COUNT} execs processed.")

if __name__ == "__main__":
    run_gen()
