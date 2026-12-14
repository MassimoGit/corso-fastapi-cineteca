"""I registi: creazione, duplicato e conteggio dei film."""


def test_create_director_returns_201(admin_client):
    response = admin_client.post("/directors", json={"name": "Denis Villeneuve"})
    assert response.status_code == 201
    assert response.json()["name"] == "Denis Villeneuve"


def test_create_director_twice_returns_409(admin_client):
    admin_client.post("/directors", json={"name": "Denis Villeneuve"})
    response = admin_client.post("/directors", json={"name": "Denis Villeneuve"})
    assert response.status_code == 409
    assert response.json() == {"detail": "director Denis Villeneuve already exists"}


def test_a_director_without_movies_counts_zero(admin_client):
    admin_client.post("/directors", json={"name": "Denis Villeneuve"})
    stats = admin_client.get("/stats/movies-per-director").json()
    assert stats == [
        {"director": "Christopher Nolan", "movies": 2},
        {"director": "Sergio Leone", "movies": 1},
        {"director": "Denis Villeneuve", "movies": 0},
    ]


def test_list_directors_with_movies_has_the_movies_inside(client):
    directors = client.get("/directors/with-movies").json()
    assert [(director["name"], len(director["movies"])) for director in directors] == [
        ("Christopher Nolan", 2),
        ("Sergio Leone", 1),
    ]


def test_get_director_returns_the_director_with_his_movies(client):
    response = client.get("/directors/2")
    assert response.status_code == 200
    assert response.json()["name"] == "Sergio Leone"
    assert [movie["title"] for movie in response.json()["movies"]] == ["Il buono, il brutto, il cattivo"]


def test_get_director_returns_404_for_an_unknown_id(client):
    response = client.get("/directors/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "director 999 not found"}


NEW_MOVIE = {"title": "Per un pugno di dollari", "release_year": 1964, "runtime_min": 99, "purchase_price_eur": 500}


def test_add_movie_to_director_returns_201(admin_client):
    response = admin_client.post("/directors/2/movies", json=NEW_MOVIE)
    assert response.status_code == 201
    assert response.json()["director_id"] == 2
    assert len(admin_client.get("/directors/2").json()["movies"]) == 2


def test_add_movie_to_director_returns_404_for_an_unknown_director(admin_client):
    assert admin_client.post("/directors/999/movies", json=NEW_MOVIE).status_code == 404


def test_add_movie_to_director_twice_returns_409(admin_client):
    assert admin_client.post("/directors/2/movies", json=NEW_MOVIE).status_code == 201
    response = admin_client.post("/directors/2/movies", json=NEW_MOVIE)
    assert response.status_code == 409
    assert response.json() == {"detail": "movie already in the catalogue"}
