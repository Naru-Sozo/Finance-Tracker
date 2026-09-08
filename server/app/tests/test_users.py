def test_get_users(client):
    response = client.get("/users")

    assert response.status_code == 200


def test_create_user(client):
    response = client.post(
        "/users",
        json={
            "name": "John Doe",
            "email": "johnnydoe@example.com",
            "password": "password123!"
        }
    )

    assert response.status_code == 201


def test_get_user(client):
    response = client.get("/users")

    assert response.status_code == 200


def test_update_user(client):
    response = client.put(
        "/api/users/1",
        json={
            "username": "updated_john"
        }
    )

    assert response.status_code == 200


def test_delete_user(client):
    response = client.delete("/users")

    assert response.status_code == 200