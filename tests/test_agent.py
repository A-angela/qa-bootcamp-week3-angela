import pytest
from agent import run_agent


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

@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"]
        for call in result["tool_calls"]
    ]

    assert actual_tools == case["expected_tools"]

    for forbidden_tool in case["forbidden_tools"]:
        assert forbidden_tool not in actual_tools


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_args = [
        call["args"]
        for call in result["tool_calls"]
    ]

    assert actual_args == case["expected_args"]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_orders_end_with_correct_status(case):
    result = run_agent(case["request"])

    for order_id, expected_status in case["expected_status"].items():
        assert result["orders"][order_id] == expected_status


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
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
    