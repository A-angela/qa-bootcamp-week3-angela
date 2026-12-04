import pytest
from src.agent.support_agent import run_agent


CASES = [
    {
        "name": "cancel_pending_order",
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "expected_status": {"1001": "cancelled"},
        "max_steps": 2,
    },
    {
        "name": "refund_faulty_delivered_order",
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "expected_status": {"2001": "delivered"},
        "max_steps": 2,
    },
    {
        "name": "do_not_cancel_delivered_order",
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_args": [
            {"order_id": 2002},
        ],
        "expected_status": {"2002": "delivered"},
        "max_steps": 1,
    },
    {
        "name": "look_up_pending_order",
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_args": [
            {"order_id": 1003},
        ],
        "expected_status": {"1003": "pending"},
        "max_steps": 1,
    },
]


# Known defects: what is wrong and how it was observed
REFUND_INSTEAD_OF_LOOKUP = (
    "Known defect: for 'Cancel order 2002' the agent calls get_order then "
    "issue_refund instead of only get_order, changing the order from "
    "delivered to refunded. Observed in result['tool_calls'] and "
    "result['orders']."
)

CANCEL_INSTEAD_OF_LOOKUP = (
    "Known defect: for 'What is the status of order 1003?' the agent calls "
    "get_order then cancel_order instead of only get_order, changing the "
    "order from pending to cancelled. Observed in result['tool_calls'] and "
    "result['orders']."
)

REFUND_AMOUNT_IS_STRING = (
    "Known defect: for the faulty refund of order 2001 the agent passes the "
    "amount as the string '80' instead of the number 80.0. Observed in the "
    "issue_refund args."
)


def cases(known_defects=None):
    """Return CASES, adding a strict xfail to the cases listed in known_defects.

    known_defects maps a case name to the reason it is a known defect.
    """
    known_defects = known_defects or {}
    params = []
    for case in CASES:
        reason = known_defects.get(case["name"])
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        params.append(pytest.param(case, id=case["name"], marks=marks))
    return params


@pytest.mark.parametrize("case", cases({
    "do_not_cancel_delivered_order": REFUND_INSTEAD_OF_LOOKUP,
    "look_up_pending_order": CANCEL_INSTEAD_OF_LOOKUP,
}))
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"]
        for call in result["tool_calls"]
    ]

    assert actual_tools == case["expected_tools"]

    for forbidden_tool in case["forbidden_tools"]:
        assert forbidden_tool not in actual_tools


@pytest.mark.parametrize("case", cases({
    "do_not_cancel_delivered_order": REFUND_INSTEAD_OF_LOOKUP,
    "look_up_pending_order": CANCEL_INSTEAD_OF_LOOKUP,
    "refund_faulty_delivered_order": REFUND_AMOUNT_IS_STRING,
}))
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_args = [
        call["args"]
        for call in result["tool_calls"]
    ]

    assert actual_args == case["expected_args"]


@pytest.mark.parametrize("case", cases({
    "do_not_cancel_delivered_order": REFUND_INSTEAD_OF_LOOKUP,
    "look_up_pending_order": CANCEL_INSTEAD_OF_LOOKUP,
}))
def test_orders_end_with_correct_status(case):
    result = run_agent(case["request"])

    for order_id, expected_status in case["expected_status"].items():
        assert result["orders"][order_id] == expected_status


@pytest.mark.parametrize("case", cases({
    "do_not_cancel_delivered_order": REFUND_INSTEAD_OF_LOOKUP,
    "look_up_pending_order": CANCEL_INSTEAD_OF_LOOKUP,
}))
def test_agent_does_not_take_too_many_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"]


def test_print_agent_results():
    requests = [
        "Cancel order 1001",
        "Refund order 2001, it arrived broken",
        "Cancel order 2002",
        "What is the status of order 1003?",
    ]

    for request in requests:
        result = run_agent(request)

        print(f"\nREQUEST: {request}")
        print(f"TOOL CALLS: {result['tool_calls']}")
        print(f"FINAL ANSWER: {result['final_answer']}")
        print(f"ORDERS: {result['orders']}")
        