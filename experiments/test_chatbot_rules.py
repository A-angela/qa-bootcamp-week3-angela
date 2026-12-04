import pytest
from chatbot import all_answers, ask

def rule_check(question, answer):
    answer = answer.lower()

    if "hammer" in question.lower():
        return "yes" in answer and "within a month" in answer or "within a month" in answer

    if "drill" in question.lower():
            return "14 days" in answer or "two weeks" in answer

    if "refund" in question.lower():
                return "5 to 7" in answer
    
    if "broken" in question.lower():
                return "free" in answer or "we cover" in answer

    if "final sale" in question.lower():
                return "cannot be returned" in answer or "not eligible" in answer

    return False


label = {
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


import pytest
from chatbot import all_answers


# @pytest.mark.parametrize("item", all_answers())
# def test_rule_check_agrees_with_label(item):
#     answer_id = item["id"]
#     question = item["question"]
#     answer = item["answer"]

#     expected_label = label[answer_id]

#     assert rule_check(question, answer) == expected_label

def test_question_one_is_reliable():
    question = "Can I return a hammer I bought 3 weeks ago?"
    passed_answers = 0

    for i in range(10):
        answer = ask(question)
        passed = rule_check(question, answer)

        if passed:
            passed_answers += 1

        print(f"\nAttempt {i + 1}:")
        # print(f"Answer: {answer}")
        print(f"Passed rule check: {passed}")

    print(f"\nFinal result: {passed_answers}/10 answers passed")

    assert passed_answers >= 8