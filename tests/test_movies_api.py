"""Le routes dei film, provate con il TestClient sullo schema cineteca_test.

I dati di partenza (conftest.py): 1 Interstellar, 2 Inception (Nolan), 3 Il buono, il brutto, il cattivo (Leone).
"""
from sqlalchemy import func, select

from app.models import Review


def test_list_movies_returns_the_catalogue(client):
    response = client.get("/movies")
    assert response.status_code == 200
    titles = [movie["title"] for movie in response.json()]
    assert titles == ["Interstellar", "Inception", "Il buono, il brutto, il cattivo"]


def test_list_movies_filters_by_max_runtime(client):
    response = client.get("/movies", params={"max_runtime": 150})
    assert [movie["title"] for movie in response.json()] == ["Inception"]


def test_get_movie_returns_the_movie(client):
    response = client.get("/movies/1")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {
        "title": "Interstellar",
        "director_id": 1,
        "release_year": 2014,
        "runtime_min": 169,
        "plot": None,
        "movie_id": 1,
    }


def test_get_movie_returns_404_for_an_unknown_id(client):
    response = client.get("/movies/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "movie 999 not found"}


def test_get_movie_returns_422_for_an_id_that_is_not_a_number(client):
    response = client.get("/movies/abc")
    assert response.status_code == 422
    assert list(response.json()["errors"]) == ["movie_id"]


def test_create_movie_returns_201_and_the_movie_can_be_read_back(admin_client, movie_data):
    response = admin_client.post("/movies", json=movie_data)
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == "La città incantata"
    assert admin_client.get(f"/movies/{created['movie_id']}").json() == created


def test_create_movie_twice_returns_409(admin_client, movie_data):
    assert admin_client.post("/movies", json=movie_data).status_code == 201
    response = admin_client.post("/movies", json=movie_data)
    assert response.status_code == 409
    assert response.json() == {"detail": "movie already in the catalogue or director_id not found"}


def test_create_movie_with_an_unknown_director_returns_409(admin_client, movie_data):
    movie_data["director_id"] = 99
    assert admin_client.post("/movies", json=movie_data).status_code == 409


def test_the_catalogue_still_works_after_a_409(admin_client, movie_data):
    movie_data["director_id"] = 99
    assert admin_client.post("/movies", json=movie_data).status_code == 409
    assert admin_client.get("/movies").status_code == 200


def test_create_movie_with_an_invalid_year_returns_422(admin_client, movie_data):
    movie_data["release_year"] = 1500
    response = admin_client.post("/movies", json=movie_data)
    assert response.status_code == 422
    assert list(response.json()["errors"]) == ["release_year"]


def test_update_movie_changes_only_the_given_field(admin_client):
    response = admin_client.patch("/movies/1", json={"runtime_min": 170})
    assert response.status_code == 200
    assert response.json()["runtime_min"] == 170
    assert response.json()["title"] == "Interstellar"


def test_delete_movie_also_deletes_its_reviews(admin_client, session):
    reviews_before = session.scalar(select(func.count()).select_from(Review).where(Review.movie_id == 1))
    assert reviews_before == 1
    assert admin_client.delete("/movies/1").status_code == 204
    assert admin_client.get("/movies/1").status_code == 404
    assert session.scalar(select(func.count()).select_from(Review).where(Review.movie_id == 1)) == 0


def test_get_movie_detail_has_director_and_cast(client):
    detail = client.get("/movies/1/detail").json()
    assert detail["director"]["name"] == "Christopher Nolan"
    assert [(role["actor"]["name"], role["character_name"]) for role in detail["cast"]] == [
        ("Matthew McConaughey", "Joseph Cooper")
    ]


def test_update_movie_returns_404_for_an_unknown_id(staff_client):
    response = staff_client.patch("/movies/999", json={"runtime_min": 170})
    assert response.status_code == 404
    assert response.json() == {"detail": "movie 999 not found"}


def test_delete_movie_returns_404_for_an_unknown_id(admin_client):
    response = admin_client.delete("/movies/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "movie 999 not found"}


def test_list_movies_with_director_has_the_director_inside(client):
    movies = client.get("/movies/with-director").json()
    assert [(movie["title"], movie["director"]["name"]) for movie in movies] == [
        ("Interstellar", "Christopher Nolan"),
        ("Inception", "Christopher Nolan"),
        ("Il buono, il brutto, il cattivo", "Sergio Leone"),
    ]


def test_list_cast_roles_returns_actor_and_character(client):
    response = client.get("/movies/1/cast-roles")
    assert response.status_code == 200
    assert response.json() == [{"actor": "Matthew McConaughey", "character": "Joseph Cooper"}]


def test_list_cast_roles_returns_404_for_an_unknown_movie(client):
    assert client.get("/movies/999/cast-roles").status_code == 404


def test_create_movie_with_director_creates_both(staff_client, movie_data):
    body = {key: value for key, value in movie_data.items() if key != "director_id"}
    body["director_name"] = "Hayao Miyazaki"
    response = staff_client.post("/movies/with-director", json=body)
    assert response.status_code == 201
    assert response.json()["director"]["name"] == "Hayao Miyazaki"
    assert response.json()["title"] == "La città incantata"


def test_create_movie_with_an_existing_director_name_returns_409(staff_client, movie_data):
    body = {key: value for key, value in movie_data.items() if key != "director_id"}
    body["director_name"] = "Christopher Nolan"
    response = staff_client.post("/movies/with-director", json=body)
    assert response.status_code == 409
    assert response.json() == {"detail": "movie or director already in the catalogue"}


def test_add_cast_member_returns_201(staff_client):
    response = staff_client.post("/movies/1/cast", json={"actor_id": 2, "character_name": "Un cowboy"})
    assert response.status_code == 201
    assert response.json() == {"character_name": "Un cowboy", "actor": {"actor_id": 2, "name": "Clint Eastwood"}}
    assert len(staff_client.get("/movies/1/detail").json()["cast"]) == 2


def test_add_cast_member_returns_404_for_an_unknown_movie(staff_client):
    response = staff_client.post("/movies/999/cast", json={"actor_id": 2, "character_name": "Un cowboy"})
    assert response.status_code == 404


def test_add_cast_member_returns_409_for_an_unknown_actor(staff_client):
    response = staff_client.post("/movies/1/cast", json={"actor_id": 999, "character_name": "Un cowboy"})
    assert response.status_code == 409
    assert response.json() == {"detail": "actor 999 does not exist or is already in the cast"}


def test_add_cast_member_returns_409_for_an_actor_already_in_the_cast(staff_client):
    response = staff_client.post("/movies/1/cast", json={"actor_id": 1, "character_name": "Un cowboy"})
    assert response.status_code == 409
    assert response.json() == {"detail": "actor 1 does not exist or is already in the cast"}


def test_assign_director_changes_the_director(staff_client):
    response = staff_client.patch("/movies/1/director", json={"director_id": 2})
    assert response.status_code == 200
    assert response.json()["director"]["name"] == "Sergio Leone"
    assert staff_client.get("/movies/1").json()["director_id"] == 2


def test_assign_director_returns_404_for_an_unknown_movie_or_director(staff_client):
    assert staff_client.patch("/movies/999/director", json={"director_id": 2}).status_code == 404
    assert staff_client.patch("/movies/1/director", json={"director_id": 999}).status_code == 404
