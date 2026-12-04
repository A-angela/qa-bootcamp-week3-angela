from difflib import SequenceMatcher
from chatbot import all_answers


# Setting a threshold for similarity score.
THRESHOLD = 0.65


labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,

    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,

    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": True,

    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,

    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


references = {
    "q1": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, if they are unused and in the original packaging."
    ),
    "q2": (
        "Power tools can be returned within 14 days of delivery, "
        "if they are unused and in the original packaging."
    ),
    "q3": (
        "Refunds go back to the original payment method within "
        "5 to 7 business days after we receive the returned item."
    ),
    "q4": (
        "Return shipping is free if the item is faulty "
        "or we sent the wrong item."
    ),
    "q5": "Items marked Final Sale cannot be returned.",
}


outcomes = {
    "Caught a bad answer": [],
    "Passed a good answer": [],
    "Missed a bad answer": [],
    "Flagged a good answer": [],
}


for item in all_answers():
    answer_id = item["id"]
    answer = item["answer"]

    # q1a, q1b, etc. become q1
    question_id = answer_id[:2]
    reference = references[question_id]

    score = SequenceMatcher(
        None,
        answer.lower(),
        reference.lower(),
    ).ratio()

    similarity_passed = score >= THRESHOLD
    human_label = labels[answer_id]

    if human_label is False and similarity_passed is False:
        outcome = "Caught a bad answer"
    elif human_label is True and similarity_passed is True:
        outcome = "Passed a good answer"
    elif human_label is False and similarity_passed is True:
        outcome = "Missed a bad answer"
    else:
        outcome = "Flagged a good answer"

    outcomes[outcome].append(answer_id)

    print(
        f"{answer_id}: "
        f"score={score:.3f}, "
        f"human_label={human_label}, "
        f"similarity_passed={similarity_passed}, "
        f"{outcome}"
    )


print("\nSummary")
print(f"Threshold: {THRESHOLD}")

for outcome, answer_ids in outcomes.items():
    example = answer_ids[0] if answer_ids else "None"
    print(
        f"{outcome}: "
        f"count={len(answer_ids)}, "
        f"example={example}"
    )

#test to chech similarity score
def test_similarity_scores_are_valid():
    for item in all_answers():
        answer_id = item["id"]
        answer = item["answer"]

        question_id = answer_id[:2]
        reference = references[question_id]

        score = SequenceMatcher(
            None,
            answer.lower(),
            reference.lower(),
        ).ratio()

        assert 0 <= score <= 1

def test_print_judge_set():
    judge_ids = {
        "q1b",
        "q1c",
        "q1d",
        "q2c",
        "q3b",
        "q3d",
        "q4d",
        "q5b",
    }

    for item in all_answers():
        if item["id"] in judge_ids:
            print(f"\nID: {item['id']}")
            print(f"Question: {item['question']}")
            print(f"Answer: {item['answer']}")