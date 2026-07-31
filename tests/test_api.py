import pytest
from fastapi.testclient import TestClient
from src.main import app, expenses_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    """Clear in-memory database before every test run."""
    expenses_db.clear()


def test_add_expense():
    payload = {
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food",
        "date": "2026-07-30"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "Groceries"
    assert data["amount"] == 45.50


def test_view_and_filter_expenses():
    client.post("/expenses", json={"title": "Coffee", "amount": 5.0, "category": "Food", "date": "2026-07-30"})
    client.post("/expenses", json={"title": "Bus Ticket", "amount": 2.5, "category": "Transport", "date": "2026-07-30"})

    all_res = client.get("/expenses")
    assert len(all_res.json()) == 2

    food_res = client.get("/expenses?category=Food")
    assert len(food_res.json()) == 1
    assert food_res.json()[0]["title"] == "Coffee"


def test_calculate_totals():
    client.post("/expenses", json={"title": "Lunch", "amount": 15.0, "category": "Food", "date": "2026-07-30"})
    client.post("/expenses", json={"title": "Dinner", "amount": 25.0, "category": "Food", "date": "2026-07-30"})
    client.post("/expenses", json={"title": "Taxi", "amount": 10.0, "category": "Transport", "date": "2026-07-30"})

    total_res = client.get("/expenses/total")
    assert total_res.json()["total"] == 50.0

    food_total_res = client.get("/expenses/total?category=Food")
    assert food_total_res.json()["total"] == 40.0


def test_delete_expense():
    add_res = client.post("/expenses", json={"title": "Movie", "amount": 12.0, "category": "Entertainment", "date": "2026-07-30"})
    expense_id = add_res.json()["id"]

    del_res = client.delete(f"/expenses/{expense_id}")
    assert del_res.status_code == 200

    get_res = client.get("/expenses")
    assert len(get_res.json()) == 0

    fail_res = client.delete(f"/expenses/{expense_id}")
    assert fail_res.status_code == 404
