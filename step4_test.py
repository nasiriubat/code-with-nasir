import step1_ask, step2_notes

TESTS = [
    ("How many days do I have to return a bike light?", "45"),
    ("What does it cost to fix a flat tyre?", "18"),
    ("How much is a full service?", "79"),
    ("Is delivery free for an order of 80 euros?", "yes|free"),
    ("What does delivery cost for an order of 20 euros?", "6"),
    ("How long is the warranty on the frame?", "5|five"),
    ("How big is the student discount on accessories?", "12"),
    ("What does it cost to rent a bike for a day?", "25"),
    ("Are you open on Monday?", "no|closed"),
    ("Do you sell skateboards?", "don't know|do not know|not have"),
]

for name, step in [("without notes", step1_ask), ("with notes", step2_notes)]:
    score = 0
    for question, right in TESTS:
        reply = step.answer(question)
        ok = any(r in reply.lower() for r in right.split("|"))
        score += ok
        print("ok  " if ok else "FAIL", question, "" if ok else "\n       " + reply[:68])
    print(f"--> {name}: {score} of {len(TESTS)}\n")
