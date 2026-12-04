# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |
| `sql/data-quality.sql/` | SQL queries to check on various rules for the data in bd. |
| `python_basics//` | Practise python modules and commands |
| `src/profile_validator.py/` | Users' profile validations rewritten in python. Checks user set notification, turned off and did not set anything at all.|

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Setup

Install the packages:

```bash
pip install -r requirements.txt
```

## Running the tests

Run the regular regression tests in `tests/`:

```bash
pytest
```

Run the chatbot experiments separately:

```bash
pytest experiments/
```

Use `-v` to display each test name:

```bash
pytest -v
```

Use `-s` to display output printed by the tests:

```bash
pytest -s experiments/
```

Use `-rx` to display the reasons for tests marked as expected failures:

```bash
pytest -rx
```

## Imports

Because `pytest.ini` adds `src/` to Python's import path, tests can import the application code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```
## Test coverage

### Chatbot experiments

The `experiments/test_chatbot_rules.py` file contains rule-based checks for the returns-policy chatbot. It compares human labels with simple keyword and policy checks and uses parameterized tests to evaluate multiple chatbot answers.

It also includes a repeated-run reliability experiment that asks the same question multiple times and counts how many answers pass the rule check.

The similarity experiment compares chatbot answers with reference policy answers using Python's built-in `difflib` and a selected similarity threshold. It classifies results as answers that were caught, passed, missed, or incorrectly flagged.

### Agent regression tests

The `tests/test_agent.py` file contains regression tests for the mock customer-support agent. The tests check whether the agent:

- Selects the correct tools in the correct order.
- Uses the correct order IDs and refund amounts.
- Leaves orders in the expected final state.
- Avoids unnecessary steps and forbidden tools.

The `tests/test_capstone_ai_features.py` file focuses on two risks:

- Correctly cancelling a pending order.
- Looking up an order's status without changing the order.

### Database tests

The `tests/test_capstone_shop_database.py` file checks database integrity rules, including:

- Every order references an existing customer.
- Every order item references an existing product.

The `tests/test_shop_data.py` file checks additional data-integrity rules, including valid customer references and unique customer email addresses.

### Known expected failures

Some tests are marked with `xfail(strict=True)` because they expose confirmed defects in the mock agent or shop database.

Known defects include:

- The agent attempts to refund delivered order `2002` when asked to cancel it.
- The agent cancels order `1003` when the customer only asks for its status.
- The agent passes the refund amount as the string `"80"` instead of the numeric value `80.0`.
- Orders `1`, `24`, and `48` reference customers that do not exist.
- Some customer email addresses are duplicated in the database.

These tests should appear as `XFAIL` rather than ordinary failures. The assertions and expected values remain unchanged so that the defects remain visible.

With `strict=True`, a test that unexpectedly starts passing is reported as a failure. This is useful because it alerts the team that the known defect may have been fixed and that the test or `xfail` marker should be reviewed.

## Continuous Integration

GitHub Actions runs the regular test suite automatically after code is pushed.

The workflow is located at:

```text
.github/workflows/tests.yml
```

The workflow creates a clean environment, installs Python and the project dependencies, and runs:

```bash
pytest
```

This checks that the tests work outside the local development environment.

### CI test commands

To run the same regular test suite locally:

```bash
pytest
```

To see the reasons for expected failures:

```bash
pytest -rx
```

The chatbot experiments are kept separate and can be run locally with:

```bash
pytest experiments/
```
