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

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

The experiments/test_chatbot_rules.py file contains rule-based checks for the returns-policy chatbot. It uses human labels to compare expected answer quality with simple keyword and policy checks, including parameterized tests across the chatbot's answers. It also includes a repeated-run reliability check for asking the same question multiple times.

The similarity experiment compares chatbot answers with reference policy answers using Python's built-in difflib and a selected similarity threshold. These experiments help identify answers that are caught, passed, missed, or incorrectly flagged by automated evaluation methods.


Agent regression tests

The tests/test_agent.py file contains regression tests for the mock customer-support agent. The tests verify that the agent:

•
Selects the correct tools in the correct order.

•
Uses the exact order IDs and refund amounts required.

•
Leaves orders in the expected final state.

•
Does not take unnecessary steps or call forbidden tools.

The tests intentionally expose known defects in the mock agent, including incorrect tool selection, incorrect state changes, and an incorrect refund argument type.



