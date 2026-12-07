from jobfeed.feed import load, search

jobs = load()


def test_city_filter():
    results = search(jobs, city="Pune")
    assert results
    assert all(j["city"] == "Pune" for j in results)


def test_role_filter():
    results = search(jobs, city="Pune", role_contains="analyst")
    assert results
    assert all("analyst" in j["title"].lower() for j in results)


def test_newest_first():
    results = search(jobs)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)


def test_no_results():
    assert search(jobs, city="UnknownCity") == []