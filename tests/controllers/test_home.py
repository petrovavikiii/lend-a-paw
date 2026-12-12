def test_home_page_introduces_the_shelter(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Lend a Paw" in response.data
    assert b"dog shelter" in response.data
