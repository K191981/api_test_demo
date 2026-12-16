import pytest
import requests

def test_get_posts(base_url):
    response = requests.get(f"{base_url}/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0

@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_single_post(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")
    assert response.status_code == 200
    assert response.json()["id"] == post_id

def test_create_post(base_url):
    payload = {"title": "foo", "body": "bar", "userId": 1}
    response = requests.post(f"{base_url}/posts", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == "foo"