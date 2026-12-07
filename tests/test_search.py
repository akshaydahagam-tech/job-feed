from jobfeed.feed import load, search, fresher_feed
from app import app

def test_search_sorted_and_clean():
    r = search(load())
    assert r == fresher_feed(load()) or len(r) == len(fresher_feed(load()))
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)

def test_city_and_query():
    r = search(load(), city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)

def test_fresher_only_false_is_superset():
    assert len(search(load(), fresher_only=False)) > len(search(load()))

def test_endpoint():
    d = app.test_client().get("/jobs?city=Pune&q=analyst").get_json()
    assert d and all(j["city"] == "Pune" for j in d)
