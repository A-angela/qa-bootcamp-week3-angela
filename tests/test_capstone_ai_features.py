import pytest
from agent.support_agent import run_agent


@pytest.mark.parametrize(
    "user_message, order_id, expected_tools, expected_status",
    [
        pytest.param(
            "Cancel order 1001",
            "1001",
            ["get_order", "cancel_order"],
            "cancelled",
            id="pending-order-is-cancelled",
        ),
        pytest.param(
            "What is the status of order 1003?",
            "1003",
            ["get_order"],
            "pending",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Known defect: for a status-only request on order 1003 "
                    "the agent calls get_order then cancel_order, changing "
                    "the order from pending to cancelled. Observed in "
                    "result['tool_calls'] and result['orders']."
                ),
            ),
            id="status-lookup-does-not-change-order",
        ),
    ],
)
def test_agent_tools_and_order_state(
    user_message, order_id, expected_tools, expected_status
):
    result = run_agent(user_message)

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert actual_tools == expected_tools
    assert result["orders"][order_id] == expected_status