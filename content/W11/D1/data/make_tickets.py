"""Generate the shared bank support-ticket dataset used on 14 and 15 December.

Run once:  python data/make_tickets.py
Writes:    data/tickets.csv

Columns
  ticket_id      T00001 ...
  created_at     ISO date the ticket arrived
  channel        email / app_chat / web_form
  text           the customer's message
  route          CARDS, PAYMENTS, ACCOUNTS, LOANS, FRAUD, HUMAN
  split          train / test (frozen; never re-split)
  wording        seen = phrased like the training tickets; new = phrasing never seen in training (test only)
  entities_gold  JSON list of [start, end, label] spans, labels PRODUCT / ORDER_ID / DATE
  duplicate_of   for a resent ticket, the ticket_id of the first copy; empty otherwise

The data is synthetic, built from templates with slot filling, typos and a small
amount of label noise, so that no method scores 100%.
"""
import json
import random
import re
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

SEED = 2026
rng = random.Random(SEED)

# ---------------------------------------------------------------- slot values
PRODUCTS = {
    "card": ["Platinum Credit Card", "Rewards Credit Card", "Classic Debit Card",
             "Rupay Debit Card", "Forex Card", "credit card", "debit card"],
    "account": ["Savings Account", "Salary Account", "Current Account",
                "Fixed Deposit", "Recurring Deposit", "savings account"],
    "loan": ["Home Loan", "Personal Loan", "Car Loan", "Education Loan",
             "Gold Loan", "personal loan", "home loan"],
    "channel": ["mobile app", "NetBanking", "net banking"],
}
# Every catalogue name is a gold PRODUCT wherever it appears, including inside the
# template wording ("UPI payment failed"), longest name first.
CATALOGUE = sorted({p for v in PRODUCTS.values() for p in v} | {"UPI"}, key=len, reverse=True)
MERCHANTS = ["Amazon", "Flipkart", "Swiggy", "Zomato", "BigBasket", "IRCTC",
             "Myntra", "MakeMyTrip", "Uber", "an electricity board"]
AMOUNTS = ["Rs 499", "Rs 1,250", "Rs 2,999", "Rs 4,500", "Rs 12,000", "Rs 18,750",
           "Rs 25,000", "Rs 349", "Rs 7,800", "INR 3,200", "₹950", "₹15,000"]
MONTHS = ["Nov", "Dec", "November", "December"]


def order_id():
    k = rng.random()
    if k < 0.22:
        return f"ORD-{rng.randint(100000, 999999)}"
    if k < 0.40:
        return f"TXN{rng.randint(10**9, 10**10 - 1)}"
    if k < 0.58:
        return str(rng.randint(10**11, 10**12 - 1))                      # 12-digit UTR
    if k < 0.74:
        return f"CMP-2026-{rng.randint(100000, 999999)}"                 # complaint no.
    if k < 0.88:
        return f"{rng.randint(401, 408)}-{rng.randint(10**6, 10**7-1)}-{rng.randint(10**6, 10**7-1)}"
    return f"REF{rng.randint(10000, 99999)}"


def a_date():
    k = rng.random()
    d = date(2026, 11, 1) + timedelta(days=rng.randint(0, 44))
    if k < 0.22:
        return f"{d.day} {rng.choice(MONTHS)}"
    if k < 0.40:
        return d.strftime("%d/%m/%Y")
    if k < 0.52:
        suf = "th" if 11 <= d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
        return f"{d.day}{suf} {rng.choice(['December', 'November'])}"
    if k < 0.68:
        return "yesterday"
    if k < 0.80:
        return rng.choice(["last Friday", "last Monday", "last week", "this morning"])
    if k < 0.90:
        return rng.choice(["Monday", "Saturday", "Tuesday"])
    return d.isoformat()


def product(kind):
    return rng.choice(PRODUCTS[kind])


# ---------------------------------------------------------------- templates
# {P:card} = product slot, {ID} = order/reference id, {D} = date,
# {AMT} = amount, {M} = merchant. Only P, ID and D are gold entities.
T = {
"CARDS": [
    "my {P:card} is not working at any shop since {D}",
    "card got declined at {M} even though I have limit on my {P:card}",
    "please increase the limit on my {P:card}",
    "I want to block my {P:card}, I lost it {D}",
    "lost my wallet {D}, need a replacement {P:card}",
    "new {P:card} not delivered yet, applied on {D}",
    "how do I set the pin for my {P:card}",
    "annual fee of {AMT} charged on my {P:card}, please reverse it",
    "my {P:card} expired, when will the renewed card come",
    "contactless payment not working on {P:card}",
    "international transactions are disabled on my {P:card}, please enable",
    "reward points not credited for {M} purchase on {P:card}",
    "card stuck in ATM {D}, need it back or a new one",
    "convert my {AMT} purchase on {P:card} to EMI",
    "credit card statement shows wrong due date",
    "my card is blocked after entering wrong pin 3 times",
    "need to change the billing address for my {P:card}",
    "virtual card not showing in the {P:channel}",
    "card declined at petrol pump {D}, reference {ID}",
    "upgrade my {P:card} to a higher variant please",
],
"PAYMENTS": [
    "{AMT} debited but {M} says payment failed, UTR {ID}",
    "UPI payment of {AMT} failed on {D} but money deducted, ref {ID}",
    "refund for order {ID} from {M} not received yet",
    "NEFT to my brother on {D} not credited, transaction id {ID}",
    "IMPS transfer stuck in processing since {D}",
    "money sent to wrong UPI id, please help reverse {AMT}",
    "autopay mandate for {M} not cancelled, still deducting",
    "beneficiary not getting added in {P:channel}",
    "{M} refund of {AMT} for order {ID} still pending after 10 days",
    "payment pending for {D}, amount {AMT}, txn {ID}",
    "unable to make UPI payments, says limit exceeded",
    "bill payment to {M} failed twice but debited once, {ID}",
    "how long does a failed UPI transaction take to reverse",
    "standing instruction did not execute on {D}",
    "cheque deposited on {D} not yet cleared",
    "RTGS of {AMT} returned, reference number {ID}",
    "double debit for one transaction at {M} on {D}",
    "UPI pin reset not working in the {P:channel}",
    "scan and pay QR shows error, payment not going",
    "salary credited but showing as pending in passbook",
],
"ACCOUNTS": [
    "update my mobile number linked to {P:account}",
    "need account statement for {P:account} from {D}",
    "how to close my {P:account}",
    "KYC update pending, my {P:account} is frozen",
    "minimum balance charges of {AMT} deducted from {P:account}",
    "interest not credited on my {P:account} this quarter",
    "change nominee on {P:account}",
    "unable to login to {P:channel}, password reset not working",
    "{P:channel} OTP not coming on my registered number",
    "address change request submitted on {D}, not updated",
    "please issue a new cheque book for {P:account}",
    "my {P:account} matured on {D}, amount not credited",
    "want to open a {P:account} online",
    "TDS deducted on my {P:account}, need certificate",
    "passbook not updating since {D}",
    "convert my {P:account} to a zero balance account",
    "email id change for {P:account} statements",
    "{P:channel} keeps crashing after the latest update",
    "dormant account, how to reactivate",
    "PAN not linked to my {P:account}, please update",
],
"LOANS": [
    "what is the outstanding on my {P:loan}",
    "EMI of {AMT} deducted twice for my {P:loan}",
    "want to prepay part of my {P:loan}, what are the charges",
    "need the interest certificate for my {P:loan} for tax",
    "{P:loan} EMI date change request",
    "foreclosure statement for {P:loan} needed, ref {ID}",
    "my {P:loan} application status, applied on {D}",
    "interest rate on my {P:loan} increased without notice",
    "NOC not received after closing {P:loan} on {D}",
    "EMI bounced on {D}, penalty charged {AMT}",
    "top up on existing {P:loan} possible?",
    "loan disbursement pending since {D}, application {ID}",
    "need repayment schedule for {P:loan}",
    "moratorium on {P:loan} EMIs, am I eligible",
    "property documents for {P:loan} not returned after closure",
    "insurance premium added to {P:loan} without consent",
],
"FRAUD": [
    "I did not do this transaction of {AMT} on {D}, please block my card",
    "someone used my {P:card} at {M}, I never made this payment",
    "got a call asking for OTP and now {AMT} is gone from my {P:account}",
    "unknown UPI debit of {AMT} on {D}, txn {ID}, I did not authorise",
    "received a fake SMS with a link, I clicked it, my account may be hacked",
    "my {P:card} was charged {AMT} in USD, I have never used it abroad",
    "unauthorised transactions on my {P:card} on {D}, reference {ID}",
    "someone changed my {P:channel} password, I can't login and money is missing",
    "phishing email pretending to be the bank, I entered my card details",
    "multiple small debits from {M} that I don't recognise",
    "SIM swapped and {AMT} transferred out of my account {D}",
    "I shared my screen with a caller claiming to be bank staff, now money debited",
],
"HUMAN": [
    "this is the fourth time I am writing about {ID}, nobody is helping, I want to speak to a manager",
    "my father passed away on {D}, how do we claim his {P:account} and close his {P:loan}",
    "I am filing a complaint with the banking ombudsman about {ID} if this is not solved today",
    "your agent was rude to me at the branch {D}, I want to escalate",
    "legal notice regarding my {P:loan}, my lawyer will contact you",
    "I have been charged {AMT} three times and called 6 times, escalate this NOW",
    "I am a senior citizen and cannot use the {P:channel}, please send someone to help me",
    "court order to freeze account received, need to discuss with a senior officer",
    "complaint {ID} closed without resolution, reopen and call me",
    "I want to talk to a human, the chatbot keeps looping about my {P:card}",
    "terrible service, closing all my accounts unless someone calls me today about {ID}",
    "my mother is in hospital and her {P:account} is frozen, urgent help needed",
    "disputing the decision on {ID}, I need a written explanation from a manager",
    "harassment by recovery agents for my {P:loan}, this is unacceptable",
],
}
# Wordings that appear ONLY in the test split (column wording == "new").
# Same problems, different vocabulary: this is what a live inbox looks like.
T_NEW = {
"CARDS": [
    "shops keep rejecting my plastic since {D}, swipe fails everywhere",
    "the cash machine swallowed my {P:card} {D}",
    "spending cap on my {P:card} is too low for my needs, raise it",
    "misplaced my {P:card} somewhere, freeze it and send another",
    "tap to pay stopped working on my {P:card}",
    "yearly membership fee on my {P:card} looks wrong, waive it",
    "the new plastic never arrived at my house",
    "cannot use my {P:card} overseas, it keeps getting rejected",
],
"PAYMENTS": [
    "sent {AMT} to my landlord via UPI on {D}, he never got it, ref {ID}",
    "the shop says it never got paid but my balance went down by {AMT}",
    "returned item to {M}, still waiting for my money back, order {ID}",
    "the money I transferred to my sister on {D} is in limbo",
    "subscription to {M} keeps taking money every month, stop it",
    "electricity bill paid twice through the {P:channel}, want one back",
    "my transfer bounced back, reference {ID}",
    "scanner payment at the kirana store went through twice",
],
"ACCOUNTS": [
    "I changed my phone number, link the new one to my {P:account}",
    "need last six months of transactions for a visa application",
    "cannot sign in to the {P:channel}, it says invalid credentials",
    "verification code never arrives when I try to log in",
    "shifted house on {D}, update my communication address",
    "why was my balance reduced by {AMT} for not keeping enough money",
    "my {P:account} got frozen, what documents do you need",
    "I want to shut down my {P:account} permanently",
],
"LOANS": [
    "how much do I still owe on my {P:loan}",
    "monthly instalment for my {P:loan} got taken twice",
    "I have some extra money, can I pay off my {P:loan} early",
    "need a paper showing interest paid on my {P:loan} for income tax",
    "closed my {P:loan} on {D} but no clearance letter yet",
    "my {P:loan} was sanctioned but money not released, application {ID}",
    "rate on my {P:loan} went up, nobody told me",
],
"FRAUD": [
    "money vanished from my {P:account} {D}, I never did any of this",
    "a stranger is spending on my {P:card}, payments at {M} are not mine",
    "caller said he was from the bank, I gave the code, now {AMT} is gone",
    "my card was used in another country {D}, I am at home in Pune",
    "I clicked a link in a message about KYC and lost {AMT}",
    "there are debits I don't recognise, reference {ID}, stop them",
],
"HUMAN": [
    "nobody has fixed {ID} in three weeks, I need a senior person to call me",
    "my husband died on {D}, please guide us on his {P:account}",
    "I will go to the ombudsman and the press about {ID}",
    "the branch staff insulted me {D}, I want this taken up formally",
    "stop sending me bot replies about my {P:card}, connect me to a real person",
    "my lawyer has sent you a notice about my {P:loan}",
    "recovery people are calling my office every day about my {P:loan}, this must stop",
],
}

WEIGHTS = {"PAYMENTS": .26, "CARDS": .24, "ACCOUNTS": .18, "LOANS": .12,
           "FRAUD": .10, "HUMAN": .10}

OPENERS = ["", "", "", "hi, ", "hello, ", "dear sir, ", "hi team, ", "good morning, ",
           "urgent: ", "pls help, "]
CLOSERS = ["", "", "", " thanks", " please help", " pls check", " kindly resolve",
           " thank you", " waiting for reply", " plz do the needful"]
TYPOS = {"transaction": ["transacton", "trasaction"], "received": ["recieved", "recived"],
         "payment": ["paymnet", "payemnt"], "account": ["acount", "accnt"],
         "please": ["pls", "plz", "plese"], "debited": ["debitted", "debted"],
         "refund": ["refnd", "refund"], "statement": ["statment"],
         "blocked": ["blokced", "blockd"], "declined": ["declind", "decliend"],
         "certificate": ["certificat", "certficate"], "interest": ["intrest"],
         "unauthorised": ["unauthorized", "unautherised"]}


def inject_typos(s, p=0.18):
    out = []
    for w in s.split(" "):
        key = w.lower().strip(",.")
        if key in TYPOS and rng.random() < p:
            w = w.replace(key, rng.choice(TYPOS[key]))
        out.append(w)
    return " ".join(out)


def fill(template):
    """Fill slots left to right, recording gold spans for PRODUCT / ORDER_ID / DATE."""
    template = inject_typos(template)
    text, spans, i = "", [], 0
    while i < len(template):
        if template[i] == "{":
            j = template.index("}", i)
            slot = template[i + 1:j]
            if slot.startswith("P:"):
                val, lab = product(slot[2:]), "PRODUCT"
            elif slot == "ID":
                val, lab = order_id(), "ORDER_ID"
            elif slot == "D":
                val, lab = a_date(), "DATE"
            elif slot == "AMT":
                val, lab = rng.choice(AMOUNTS), None
            elif slot == "M":
                val, lab = rng.choice(MERCHANTS), None
            else:
                raise ValueError(slot)
            if lab:
                spans.append([len(text), len(text) + len(val), lab])
            text += val
            i = j + 1
        else:
            text += template[i]
            i += 1
    return text, spans


def compose(body, spans):
    """Add a greeting/sign-off and a typing style around a ticket body; return text and gold spans."""
    opener, closer = rng.choice(OPENERS), rng.choice(CLOSERS)
    text = opener + body + closer
    spans = [[s + len(opener), e + len(opener), l] for s, e, l in spans]
    r = rng.random()
    if r < 0.30:                       # many customers type in lower case
        text = text.lower()
    elif r < 0.36:
        text = text.upper()
    for name in CATALOGUE:             # catalogue names written into the template text
        for m in re.finditer(rf"\b{re.escape(name)}\b", text, flags=re.IGNORECASE):
            if all(m.end() <= s or m.start() >= e for s, e, _ in spans):
                spans.append([m.start(), m.end(), "PRODUCT"])
    return text, sorted(spans)


def make_ticket(route, templates=T):
    body, spans = fill(rng.choice(templates[route]))
    text, all_spans = compose(body, spans)
    return text, all_spans, body, spans


def main(n=2000, n_new=260, n_dup=45):
    routes = list(WEIGHTS)
    rows = []

    def add(route, templates, wording):
        text, spans, body, body_spans = make_ticket(route, templates)
        label = route
        if rng.random() < 0.03:        # label noise: real inboxes are mislabelled too
            label = rng.choice([r for r in routes if r != route])
        rows.append({
            "created_at": (date(2026, 11, 1) + timedelta(days=rng.randint(0, 44))).isoformat(),
            "channel": rng.choice(["email", "app_chat", "app_chat", "web_form"]),
            "text": text, "route": label, "wording": wording,
            "entities_gold": json.dumps(spans), "_body": body, "_body_spans": body_spans,
        })

    for _ in range(n):
        add(rng.choices(routes, weights=[WEIGHTS[r] for r in routes])[0], T, "seen")
    for _ in range(n_new):
        add(rng.choices(routes, weights=[WEIGHTS[r] for r in routes])[0], T_NEW, "new")

    df = pd.DataFrame(rows).drop_duplicates("text").reset_index(drop=True)
    # frozen split: 25% of the "seen" wordings, stratified by route, plus every "new" wording
    seen = df[df.wording == "seen"]
    test_idx = (seen.groupby("route", group_keys=False)
                    .apply(lambda g: g.sample(frac=0.25, random_state=SEED)).index)
    df["split"] = "train"
    df.loc[test_idx, "split"] = "test"
    df.loc[df.wording == "new", "split"] = "test"
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)   # shuffle
    df.insert(0, "ticket_id", [f"T{k + 1:05d}" for k in range(len(df))])
    df["duplicate_of"] = ""

    # Resends: the same customer sends the same request again (other channel, other greeting), 1-2 days later.
    # Same body, same reference numbers, same route. All in the test split. Gold link in duplicate_of.
    originals = df[(df.split == "test") & (df.wording == "seen")].sample(n_dup, random_state=SEED)
    resends = []
    for _, o in originals.iterrows():
        text, spans = compose(o._body, o._body_spans)
        if text == o.text:
            continue
        resends.append({**o.to_dict(), "text": text, "entities_gold": json.dumps(spans),
                        "channel": rng.choice([c for c in ["email", "app_chat", "web_form"] if c != o.channel]),
                        "created_at": (date.fromisoformat(o.created_at) + timedelta(days=rng.randint(0, 2))).isoformat(),
                        "duplicate_of": o.ticket_id})
    dups = pd.DataFrame(resends)
    dups["ticket_id"] = [f"T{len(df) + k + 1:05d}" for k in range(len(dups))]
    df = pd.concat([df, dups], ignore_index=True)
    cols = ["ticket_id", "created_at", "channel", "text", "route", "split", "wording", "entities_gold", "duplicate_of"]
    out = Path(__file__).with_name("tickets.csv")
    df[cols].to_csv(out, index=False)
    print(f"{len(df)} tickets -> {out}")
    print(df.groupby(["split", "wording"]).size())


if __name__ == "__main__":
    main()
