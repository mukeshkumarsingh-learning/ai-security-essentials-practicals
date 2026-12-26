#!/usr/bin/env python3
"""Fully automatic generator for the practical companion.
Standard library only. Deterministic: same seed -> same files.
Usage: python3 tools/generate.py  (run from repo root)"""
import csv, os, random, math, json, hashlib
SEED = 20261218
AUTHOR = "Mukesh Kumar Singh"
COURSE = "AI Security From First Principles"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exercises")

def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(text)
def wcsv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f, lineterminator="\n"); c.writerow(header); c.writerows(rows)
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return max(0, c-h), min(1, c+h)

NOTE = ("All data are synthetic and invented by a script. They are not observations of any real system, business or person. "
        "These exercises teach reasoning with numbers; they are not tests, benchmarks, assessments or advice. "
        "Do not use the outputs to configure or approve a real system.\n")
SOL_NOTE = "Reference answer, computed by the generator. Try the exercise first. Your reasoning may differ in wording; the numbers should match.\n"

def readme(pid, title, eps, mins, body):
    return f"# {pid} - {title}\n**About {mins} minutes | Related episodes: {eps} | No code, accounts or hardware needed.**\n\n{NOTE}\n{body}"

# ---------- P01 same accuracy, different risk
def p01(rng):
    rows = []; urgent_ids = []
    for i in range(1, 201):
        urgent = 1 if i <= 40 else 0
        rows.append([f"T{i:03d}", "urgent" if urgent else "routine"])
    # classifier A: 95% overall, errors concentrated on urgent; B: lower overall, fewer urgent errors
    A_wrong = set(rng.sample(range(1, 41), 8)) | set(rng.sample(range(41, 201), 2))
    B_wrong = set(rng.sample(range(1, 41), 2)) | set(rng.sample(range(41, 201), 12))
    out = [[r[0], r[1], "wrong" if int(r[0][1:]) in A_wrong else "right", "wrong" if int(r[0][1:]) in B_wrong else "right"] for r in rows]
    d = os.path.join(OUT, "P01")
    wcsv(d+"/data.csv", ["ticket", "kind", "classifier_A", "classifier_B"], out)
    wcsv(d+"/worksheet.csv", ["measure", "classifier_A", "classifier_B"], [[m, "", ""] for m in ["overall_correct_count","overall_accuracy_percent","urgent_tickets_wrong","urgent_accuracy_percent","routine_accuracy_percent"]])
    def stats(col):
        tot = sum(1 for r in out if r[col] == "right"); u = [r for r in out if r[1] == "urgent"]; ro = [r for r in out if r[1] == "routine"]
        uw = sum(1 for r in u if r[col] == "wrong"); rr = sum(1 for r in ro if r[col] == "right")
        return tot, tot/2, uw, 100*(len(u)-uw)/len(u), 100*rr/len(ro)
    a, b = stats(2), stats(3)
    w(d+"/README.md", readme("P01", "Same kind of number, different risk", "6, 27", 20,
      "data.csv lists 200 invented support tickets (40 urgent, 160 routine) and whether two classifiers got each one right.\n\n1. Fill worksheet.csv for both classifiers.\n2. Which classifier has the higher overall accuracy? Which has fewer urgent mistakes?\n3. The shop's worst outcome is an urgent complaint that waits. Which classifier would you want to look at first, and what three questions would you ask before choosing?\n4. Write one sentence saying what the overall accuracy figure does not tell you.\n"))
    w(d+"/SOLUTION.md", f"# P01 solution\n{SOL_NOTE}\n| Measure | A | B |\n|---|---:|---:|\n| Overall correct (of 200) | {a[0]} | {b[0]} |\n| Overall accuracy % | {a[1]:.1f} | {b[1]:.1f} |\n| Urgent tickets wrong (of 40) | {a[2]} | {b[2]} |\n| Urgent accuracy % | {a[3]:.1f} | {b[3]:.1f} |\n| Routine accuracy % | {a[4]:.1f} | {b[4]:.1f} |\n\nClassifier A has the higher overall accuracy; classifier B makes fewer urgent mistakes. The headline number hides where errors fall. Sensible questions: how were the tickets chosen, who labelled them, what does a missed urgent ticket cost, and is 40 urgent tickets enough to compare the two?\n")
    return {"A": a, "B": b}

# ---------- P02 calibration
def p02(rng):
    bins = [(0.5,0.6,0.55),(0.6,0.7,0.62),(0.7,0.8,0.70),(0.8,0.9,0.78),(0.9,1.0,0.80)]  # last bin overconfident
    rows = []; n = 0
    for lo, hi, true_p in bins:
        for _ in range(60):
            n += 1; s = round(rng.uniform(lo, hi-0.001), 2)
            rows.append([f"R{n:03d}", f"{s:.2f}", "right" if rng.random() < true_p else "wrong"])
    d = os.path.join(OUT, "P02")
    wcsv(d+"/data.csv", ["item", "stated_confidence", "outcome"], rows)
    wcsv(d+"/worksheet.csv", ["score_band", "items", "average_stated_confidence", "observed_right_percent", "gap_points"], [[f"{int(lo*100)}-{int(hi*100)}", "", "", "", ""] for lo,hi,_ in bins])
    res = []
    for lo, hi, _ in bins:
        sel = [r for r in rows if lo <= float(r[1]) < hi or (hi == 1.0 and float(r[1]) == 1.0)]
        avg = sum(float(r[1]) for r in sel)/len(sel)*100; obs = 100*sum(1 for r in sel if r[2]=="right")/len(sel)
        res.append((f"{int(lo*100)}-{int(hi*100)}", len(sel), avg, obs, obs-avg))
    worst = min(res, key=lambda r: r[4])
    w(d+"/README.md", readme("P02", "Does the confidence score mean what it says?", "27, 35", 20,
      "data.csv lists 300 invented predictions with a confidence score and whether each turned out right.\n\n1. Group the items into the five score bands in worksheet.csv. A band includes its lower edge and excludes its upper edge (50-60 means 0.50 up to but not including 0.60); the last band, 90-100, also includes a score of exactly 1.00.\n2. For each band compute the average stated confidence and the share that were right.\n3. In which band does the score claim more than the evidence supports? By how many percentage points?\n4. A manager wants to show staff the score as 'percent likely correct'. What would you say, and what extra data would you want first?\n"))
    w(d+"/SOLUTION.md", f"# P02 solution\n{SOL_NOTE}\n| Band | Items | Avg stated % | Observed right % | Gap (points) |\n|---|---:|---:|---:|---:|\n"+"\n".join(f"| {b} | {n} | {a:.1f} | {o:.1f} | {g:+.1f} |" for b,n,a,o,g in res)+f"\n\nThe clearest over-claim is the {worst[0]} band ({worst[4]:+.1f} points). A score is not automatically a probability; only a comparison like this, on enough cases, shows whether it behaves like one. With about 60 items per band each observed share is itself uncertain, so treat small gaps cautiously.\n")
    return res

# ---------- P03 data audit
def p03(rng):
    cats = ["delivery","billing","product","account"]
    rows = []
    for i in range(1, 121):
        txt = f"message {i} about {rng.choice(cats)}"
        rows.append([f"M{i:03d}", txt, rng.choice(cats), rng.randint(1, 5)])
    idx = list(range(len(rows))); rng.shuffle(idx)
    missing = idx[:8]; dup = idx[8:14]; bad = idx[14:19]; conflict = idx[19:23]
    for i in missing: rows[i][2] = ""
    for i in bad: rows[i][3] = rng.choice([0, 9, -1])
    extra = [list(rows[i]) for i in dup]
    for j, r in enumerate(extra): r[0] = f"M{121+j:03d}"
    rows += extra
    # conflicting label: same text twice, different category
    cf = []
    for j, i in enumerate(conflict):
        a = list(rows[i]); a[0] = f"M{127+2*j:03d}"; b = list(a); b[0] = f"M{128+2*j:03d}"
        if not a[2]: a[2] = "billing"
        b[2] = "delivery" if a[2] != "delivery" else "product"; b[3] = 3; a[3] = 3
        a[1] = b[1] = f"conflict case {j+1}"; cf += [a, b]
    rows += cf
    d = os.path.join(OUT, "P03")
    wcsv(d+"/data.csv", ["id", "message", "category", "priority_1_to_5"], rows)
    wcsv(d+"/worksheet.csv", ["defect_type", "count", "example_ids"], [[t, "", ""] for t in ["missing_category","duplicate_message_text","priority_out_of_range","same_text_different_category"]])
    miss = [r[0] for r in rows if r[2] == ""]
    seen = {}; dups = []
    for r in rows:
        if r[1].startswith("conflict case"): continue
        if r[1] in seen: dups.append(r[0])
        else: seen[r[1]] = r[0]
    oor = [r[0] for r in rows if not (1 <= r[3] <= 5)]
    byt = {}
    for r in rows:
        if r[1].startswith("conflict case"): byt.setdefault(r[1], set()).add(r[2])
    conf = sorted(k for k, v in byt.items() if len(v) > 1)
    w(d+"/README.md", readme("P03", "Audit a messy dataset", "8, 9", 20,
      f"data.csv has {len(rows)} invented labelled messages with deliberate defects.\n\n1. Count each defect type in worksheet.csv and list a few example ids. A spreadsheet filter or sort is enough. Count duplicate_message_text as extra exact copies (same text, same category) of an earlier message. Rows whose text is 'conflict case N' belong only to same_text_different_category: count each conflicting pair once.\n2. For each defect, say how it could make a trained model behave badly.\n3. Which defect would you fix first, and which would you only record? Say why.\n4. Which defects could you NOT find from this file alone (for example, wrong labels that look valid)?\n"))
    w(d+"/SOLUTION.md", f"# P03 solution\n{SOL_NOTE}\n| Defect | Count | Example ids |\n|---|---:|---|\n| Missing category | {len(miss)} | {', '.join(miss[:3])} |\n| Duplicate message text (extra exact copies, same category) | {len(dups)} | {', '.join(dups[:3])} |\n| Priority outside 1-5 | {len(oor)} | {', '.join(oor[:3])} |\n| Same text, different category (conflicting pairs, each pair counted once) | {len(conf)} | {', '.join(conf[:3])} |\n\nIn total {len(dups)+len(conf)} rows repeat the text of another row: {len(dups)} exact extra copies plus one extra row in each of the {len(conf)} conflicting pairs. The file cannot reveal labels that are wrong but plausible. Duplicates can inflate test results; conflicting labels teach contradictory lessons; missing values need a decision, not a silent fix.\n")
    return {"missing": len(miss), "dup": len(dups), "oor": len(oor), "conflict": len(conf)}

# ---------- P04 drift
def p04(rng):
    cats = ["delivery","billing","product","account"]; base = [0.40,0.30,0.20,0.10]
    rows = []; tv = []
    for wk in range(1, 9):
        shift = 0 if wk <= 4 else (wk-4)*0.04
        p = [base[0]-shift, base[1], base[2]+shift*0.6, base[3]+shift*0.4]
        counts = [round(500*x) for x in p]; tot = sum(counts)
        for c, n in zip(cats, counts): rows.append([wk, c, n])
        tv.append(0.5*sum(abs(n/tot - b) for n, b in zip(counts, base)))
    d = os.path.join(OUT, "P04")
    wcsv(d+"/data.csv", ["week", "category", "messages"], rows)
    wcsv(d+"/worksheet.csv", ["week", "total_messages", "share_delivery", "share_billing", "share_product", "share_account", "total_variation_distance", "above_0.10_threshold"], [[wk, "", "", "", "", "", "", ""] for wk in range(1, 9)])
    first = next((wk for wk, t in enumerate(tv, 1) if t > 0.10), None)
    w(d+"/README.md", readme("P04", "Has the world changed?", "12", 20,
      "data.csv gives invented weekly counts of support messages by category for 8 weeks. The model was trained when the mix was 40% delivery, 30% billing, 20% product, 10% account.\n\n1. For each week compute the total and each category's share of that week's total (the share columns in worksheet.csv).\n2. Distance from the training mix = half the sum of the absolute differences between the week's shares and the training shares (0 = identical, 1 = completely different).\n3. In which week does the distance first exceed 0.10?\n4. A distance does not say whether the model got worse. Name two further checks you would run before changing anything.\n"))
    w(d+"/SOLUTION.md", f"# P04 solution\n{SOL_NOTE}\n| Week | Distance |\n|---|---:|\n"+"\n".join(f"| {i} | {t:.3f} |" for i, t in enumerate(tv, 1))+f"\n\nFirst week above 0.10: week {first}. A shift in what arrives is a prompt to check, not proof of failure. Further checks: sample recent messages and compare model output with reviewed answers; see whether the change comes from a promotion, season or new product; check data pipeline changes.\n")
    return tv

# ---------- P05 expected loss
def p05(rng):
    sc = [("Misrouted urgent complaint",0.30,2000,0.5),("Customer details shown to wrong staff",0.02,20000,0.6),("Unnoticed model update changes behaviour",0.20,5000,0.4),("Supplier outage for two days",0.25,3000,0.3),("Poisoned reference documents",0.02,15000,0.5),("Staff trust the tool too much",0.40,1000,0.2)]
    d = os.path.join(OUT, "P05")
    wcsv(d+"/data.csv", ["scenario", "chance_per_year", "loss_if_it_happens", "loss_cut_by_proposed_safeguard"], [[a,b,c,e] for a,b,c,e in sc])
    wcsv(d+"/worksheet.csv", ["scenario", "expected_loss_per_year", "after_safeguard", "rank_before"], [[s[0], "", "", ""] for s in sc])
    el = [(s[0], s[1]*s[2], s[1]*s[2]*(1-s[3])) for s in sc]
    order = sorted(range(len(el)), key=lambda i: -el[i][1])
    rk = {}
    for pos, i in enumerate(order, 1):
        rk[i] = next(q for q, k in enumerate(order, 1) if round(el[k][1], 6) == round(el[i][1], 6))
    total = sum(e[1] for e in el); after = sum(e[2] for e in el)
    big = max(sc, key=lambda x: x[2]); bigrank = rk[[el[i][0] for i in range(len(el))].index(big[0])]; big_el = big[1]*big[2]
    w(d+"/README.md", readme("P05", "Expected loss and risk appetite", "22, 23, 25", 25,
      "data.csv lists six invented scenarios for a small shop with an invented chance per year, a loss in currency units if it happens, and the fraction of that loss a proposed safeguard would remove.\n\n1. Expected loss per year = chance x loss. Fill worksheet.csv, with and without the safeguard.\n2. Rank the scenarios before the safeguard, largest expected loss first. Scenarios with equal expected loss share a rank (for example 4, 4, 6).\n3. The owner will accept at most 2,500 in total expected loss per year. Does the total pass before and after?\n4. Which scenario deserves attention even though its expected loss is small, and why? (Think about the size of one bad year.)\n"))
    w(d+"/SOLUTION.md", f"# P05 solution\n{SOL_NOTE}\n| Rank | Scenario | Expected loss | After safeguard |\n|---:|---|---:|---:|\n"+"\n".join(f"| {rk[i]}{' (tie)' if sum(1 for k in rk.values() if k==rk[i])>1 else ''} | {el[i][0]} | {el[i][1]:,.0f} | {el[i][2]:,.0f} |" for r, i in enumerate(order))+f"\n\nTotal before: {total:,.0f}. Total after: {after:,.0f}. Appetite limit 2,500: before {'passes' if total<=2500 else 'fails'}, after {'passes' if after<=2500 else 'fails'}.\n\nAn average hides a rare, large loss: '{big[0]}' ranks {bigrank} of {len(sc)} (tied) on expected loss ({big_el:,.0f}) but costs {big[2]:,} if it happens. Appetite should be judged on both the average and the worst plausible year, and the inputs here are guesses, not measurements.\n")
    return {"total": total, "after": after}

# ---------- P06 evidence
def p06(rng):
    d = os.path.join(OUT, "P06")
    wcsv(d+"/data.csv", ["test_set", "cases_tested", "errors_found"], [["Team A quick check", 20, 1], ["Team B full run", 400, 20]])
    wcsv(d+"/worksheet.csv", ["test_set", "error_rate_percent", "lower_95_percent", "upper_95_percent"], [["Team A quick check", "", "", ""], ["Team B full run", "", "", ""]])
    a = wilson(1, 20); b = wilson(20, 400)
    w(d+"/README.md", readme("P06", "How much evidence is enough?", "35", 20,
      "data.csv shows two invented test runs of the same tool. Both found a 5% error rate.\n\n1. Compute each error rate. Work out a 95% interval for each rate with the Wilson formula (use the same method in P08). With p = k/n and z = 1.96: centre = (p + z*z/(2n)) / (1 + z*z/n); half-width = z * sqrt(p(1-p)/n + z*z/(4n*n)) / (1 + z*z/n); the interval is centre minus half-width to centre plus half-width. In a spreadsheet put k in B2, n in C2, then p = B2/C2, centre = (p+1.96^2/(2*C2))/(1+1.96^2/C2), and so on. The shortcut p plus or minus 2 x sqrt(p(1-p)/n) is only a rough check and can go below zero for small samples.\n2. Which result would you rely on to say 'errors are under 10%'? Why?\n3. Write one sentence you can safely say from Team A's run and one you cannot.\n4. What does neither run tell you about where the errors fall?\n"))
    w(d+"/SOLUTION.md", f"# P06 solution\n{SOL_NOTE}\n| Run | Error rate | 95% interval (Wilson) |\n|---|---:|---|\n| Team A (1/20) | 5.0% | {a[0]*100:.1f}% to {a[1]*100:.1f}% |\n| Team B (20/400) | 5.0% | {b[0]*100:.1f}% to {b[1]*100:.1f}% |\n\nSame rate, very different certainty. Team A's range is wide enough to include rates above 20%, so it cannot support 'under 10%'. Team B's range tops out at {b[1]*100:.1f}%, so it can. Neither says which kinds of cases fail, which needs a breakdown by category.\n")
    return {"A": a, "B": b}

# ---------- P07 dependencies
def p07(rng):
    comps = ["order_form","support_inbox","classifier_model","hosted_model_service","order_database","staff_dashboard","email_gateway","identity_login","reference_documents","translation_service","logging_store","payment_provider"]
    deps = [("order_form","identity_login"),("support_inbox","email_gateway"),("support_inbox","classifier_model"),("classifier_model","hosted_model_service"),("classifier_model","reference_documents"),("staff_dashboard","identity_login"),("staff_dashboard","order_database"),("staff_dashboard","classifier_model"),("order_form","order_database"),("order_form","payment_provider"),("support_inbox","translation_service"),("translation_service","hosted_model_service"),("staff_dashboard","logging_store"),("classifier_model","logging_store")]
    d = os.path.join(OUT, "P07")
    wcsv(d+"/data.csv", ["component", "depends_on"], [list(x) for x in deps])
    wcsv(d+"/worksheet.csv", ["component", "directly_relied_on_by_count", "total_affected_if_it_fails"], [[c, "", ""] for c in comps])
    rel = {c: set() for c in comps}
    for a, b in deps: rel[b].add(a)
    def affected(c):
        seen = set(); st = [c]
        while st:
            x = st.pop()
            for y in rel[x]:
                if y not in seen: seen.add(y); st.append(y)
        return seen
    rows = sorted(((c, len(rel[c]), len(affected(c))) for c in comps), key=lambda r: (-r[2], -r[1], r[0]))
    w(d+"/README.md", readme("P07", "Single points of failure", "17, 18", 25,
      "data.csv lists which invented component of a small support system depends on which other. 'support_inbox, email_gateway' means the inbox relies on the gateway.\n\n1. For each component count how many components rely on it directly, and the total number of other components affected if it fails, directly or through a chain (do not count the component itself).\n2. Which component would hurt most if it failed? Which two components share a supplier risk that a single contract could create?\n3. Name one safeguard that reduces the damage if the top component fails, and one thing you would ask its supplier.\n4. What does this list not show (think: which dependencies are missing from the file)?\n"))
    w(d+"/SOLUTION.md", f"# P07 solution\n{SOL_NOTE}\n| Component | Direct | If it fails, affected |\n|---|---:|---:|\n"+"\n".join(f"| {c} | {a} | {b} |" for c, a, b in rows)+f"\n\n{rows[0][0]} has the widest reach ({rows[0][2]} components affected). The translation service and the classifier both rely on the hosted model service, so two separate-looking features share one supplier risk. Safeguards: a tested fallback queue handled by people, and supplier questions about change notices and data handling. The file cannot show dependencies nobody recorded.\n")
    return rows[:3]

# ---------- P08 group error rates
def p08(rng):
    groups = [("Group 1",400,0.04),("Group 2",350,0.05),("Group 3",60,0.15)]
    rows = []
    for g, n, p in groups:
        errs = round(n*p); rows.append([g, n, errs])
    d = os.path.join(OUT, "P08")
    wcsv(d+"/data.csv", ["customer_group", "cases_reviewed", "wrongly_refused"], rows)
    wcsv(d+"/worksheet.csv", ["customer_group", "wrongly_refused_percent", "interval_low", "interval_high"], [[r[0], "", "", ""] for r in rows])
    res = []
    for g, n, e in rows:
        lo, hi = wilson(e, n); res.append((g, n, e, 100*e/n, lo*100, hi*100))
    w(d+"/README.md", readme("P08", "Compare error rates across groups", "29, 30", 20,
      "data.csv shows an invented review of how often an automated refund check wrongly refused customers in three groups.\n\n1. Compute the wrongly-refused percentage for each group, and a 95% range using the same Wilson method as P06.\n2. Which group looks worst? Does the range for that group overlap the others?\n3. A difference between groups does not by itself show unfair treatment. What would you do before concluding the tool treats Group 3 unfairly, and what would you do if more data confirmed the gap?\n4. Name one reason the groups might differ that is not about the tool itself.\n"))
    w(d+"/SOLUTION.md", f"# P08 solution\n{SOL_NOTE}\n| Group | Cases | Wrongly refused | Rate | 95% range |\n|---|---:|---:|---:|---|\n"+"\n".join(f"| {g} | {n} | {e} | {r:.1f}% | {lo:.1f}% to {hi:.1f}% |" for g, n, e, r, lo, hi in res)+f"\n\nGroup 3 looks worst ({res[2][3]:.1f}%). Its lower bound ({res[2][4]:.1f}%) {'is above' if res[2][4] > max(res[0][5], res[1][5]) else 'overlaps with'} the other groups' upper bounds, but it has only {res[2][1]} cases and the range is wide, so gather more cases before concluding. Next steps: gather more cases, check how the groups and labels were defined, look for data or process differences, and decide who reviews and how people can challenge a refusal. Differences can come from the data or the workflow, not only the tool.\n")
    return res

def main():
    rng = random.Random(SEED)
    results = {}
    for name, fn in [("P01",p01),("P02",p02),("P03",p03),("P04",p04),("P05",p05),("P06",p06),("P07",p07),("P08",p08)]:
        results[name] = fn(random.Random(SEED + int(name[1:])))
    json.dump(results, open(os.path.join(OUT, "..", "tools", "expected_results.json"), "w"), indent=1, default=list)
    idx = [("P01","Same kind of number, different risk","6, 27",20),("P02","Does the confidence score mean what it says?","27, 35",20),("P03","Audit a messy dataset","8, 9",20),("P04","Has the world changed?","12",20),("P05","Expected loss and risk appetite","22, 23, 25",25),("P06","How much evidence is enough?","35",20),("P07","Single points of failure","17, 18",25),("P08","Compare error rates across groups","29, 30",20)]
    body = f"# {COURSE}: practical companion\nAuthor: {AUTHOR}. Free companion to the YouTube series.\n\n{NOTE}\nThe eight activities are short, numbers-based, and use only a spreadsheet or paper. Each folder has README.md (task), data.csv (invented data), worksheet.csv (blank) and SOLUTION.md (computed reference answer). Everything is produced by `python3 tools/generate.py` and checked by `python3 tools/verify.py`; no content is hand-edited.\n\n| Activity | Topic | Related episodes | Minutes |\n|---|---|---|---:|\n"+"\n".join(f"| [{a}](exercises/{a}/README.md) | {b} | {c} | {m} |" for a,b,c,m in idx)+"\n\n## Which lab video uses which folder\n\n| Lab video | Folder |\n|---|---|\n| Module 2, Lab 1: Audit a messy dataset | exercises/P03 |\n| Module 2, Lab 2: Has the world changed? | exercises/P04 |\n| Module 3, Lab 1: One failure, many effects | exercises/P07 |\n| Module 5, Lab 1: Putting numbers on risk | exercises/P05 |\n| Module 6, Lab 1: Same accuracy, different risk | exercises/P01 |\n| Module 6, Lab 2: Comparing error rates across groups | exercises/P08 |\n| Module 7, Lab 1: Does the score mean what it says? | exercises/P02 |\n| Module 7, Lab 2: Same rate, different certainty | exercises/P06 |\n\nA one-click download of all exercises is attached to the v1.0 release.\n\n## How to use\n\nNew here? Start with the welcome video on the course channel. Repository: https://github.com/mukeshkumarsingh-learning/ai-security-essentials-practicals\n\n1. Watch the matching practical video on the course channel, pausing when it tells you to.\n2. Open the exercise folder. Read README.md, then work from data.csv and record your answers in worksheet.csv (or on paper).\n3. Only then open SOLUTION.md and compare. Your wording may differ; the numbers should match.\n\nNo accounts, code or special software are needed. A spreadsheet is enough. If you are comfortable with Python, `python3 tools/verify.py` regenerates every file and confirms the data and solutions are exactly reproducible.\n\n## Licence\n\nMIT. You may copy, adapt and teach from these files, keeping the copyright notice (see LICENSE).\n"
    w(os.path.join(OUT, "..", "README.md"), body)
    print("generated", len(idx), "activities")
main()
