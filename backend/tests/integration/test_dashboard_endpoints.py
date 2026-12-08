'''
i use non empty user and empty user. change them in conftest authenticated user
'''

#LATEST 10
def test_read_last_10_transaction_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/latest")
    assert response.status_code==200

#MONEY FLOW
def test_read_money_flow_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/flow")
    assert response.status_code==200

def test_read_money_flow_empty(authenticated_client):
    response = authenticated_client.get("/api/v1/dashboard/flow")
    assert response.status_code == 200
    assert response.json() == []

#TOTAL
def test_read_total_all_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/total")
    assert response.status_code==200

def test_read_total_all_empty(authenticated_client):
    response = authenticated_client.get("/api/v1/dashboard/total")
    assert response.status_code == 200
    assert response.json() == []

#CATEGORIES
def test_read_categories_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/categories")
    assert response.status_code==200

def test_read_categories_empty(authenticated_client):
    response = authenticated_client.get("/api/v1/dashboard/categories")
    assert response.status_code == 200
    assert response.json() == []

#BUDGET SPENDING
def test_read_budget_spending_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/budget_spending")
    assert response.status_code==200

def test_read_budget_spending_empty(authenticated_client):
    response = authenticated_client.get("/api/v1/dashboard/budget_spending")
    assert response.status_code == 200
    assert response.json() == []

#ACCOUNT STATUS
def test_read_account_status_success(authenticated_client):
    response=authenticated_client.get(
        f"/api/v1/dashboard/account_status")
    assert response.status_code==200

