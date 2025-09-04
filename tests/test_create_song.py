
def test_create_song(client):
    response = client.post("/songs/", json={"title": "Test Song", "artist": "Test Artist", "album": "Test Album", "release_year": 2023, "genre": "Pop", "duration_seconds": 120})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Song"
    assert data["artist"] == "Test Artist"
    assert data["album"] == "Test Album"
    assert data["release_year"] == 2023
    assert data["genre"] == "Pop"
    assert data["duration_seconds"] == 120
    
def test_create_song_missing_field(client):
    response = client.post("/songs/", json={"title": "Test Song", "artist": "Test Artist", "album": "Test Album", "release_year": 2023, "genre": "Pop"})
    assert response.status_code == 422
    data = response.json()
    assert data["detail"][0]["loc"] == ["body", "duration_seconds"]