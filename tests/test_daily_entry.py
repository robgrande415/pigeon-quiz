from datetime import date, timedelta

from app import FACTS, FACT_DETAILS, FALSE_CHOICES, PHOTOS, get_daily_choices, get_daily_entry


def test_daily_entry_is_stable_for_a_date():
    day = date(2026, 5, 30)

    assert get_daily_entry(day) == get_daily_entry(day)


def test_daily_entry_changes_on_following_day():
    day = date(2026, 5, 30)

    assert get_daily_entry(day)["fact"] != get_daily_entry(day + timedelta(days=1))["fact"]
    assert get_daily_entry(day)["photo"] != get_daily_entry(day + timedelta(days=1))["photo"]


def test_fact_and_photo_catalogs_stay_aligned():
    assert len(FACTS) >= 4
    assert len(FALSE_CHOICES) >= 3
    assert len(PHOTOS) > 1


def test_daily_choices_include_one_correct_answer():
    day = date(2026, 5, 30)
    entry = get_daily_entry(day)

    assert len(entry["choices"]) == 4
    assert sum(choice["is_correct"] for choice in entry["choices"]) == 1
    assert entry["fact"] in [choice["text"] for choice in entry["choices"]]
    assert all(choice["correction"] for choice in entry["choices"])
    correct_choice = next(choice for choice in entry["choices"] if choice["is_correct"])
    assert correct_choice["correction"] == FACT_DETAILS[entry["fact"]]


def test_daily_choices_use_false_decoys():
    day = date(2026, 5, 30)
    entry = get_daily_entry(day)
    decoys = [choice["text"] for choice in entry["choices"] if not choice["is_correct"]]
    false_choice_texts = [choice["text"] for choice in FALSE_CHOICES]

    assert len(decoys) == 3
    assert all(decoy in false_choice_texts for decoy in decoys)
    assert all(decoy not in FACTS for decoy in decoys)


def test_false_decoys_include_corrections():
    assert all(choice["text"] for choice in FALSE_CHOICES)
    assert all(choice["correction"] for choice in FALSE_CHOICES)


def test_catalog_includes_one_hundred_additional_false_choices():
    assert len(FALSE_CHOICES) == 112
    assert len({choice["text"] for choice in FALSE_CHOICES}) == 112


def test_false_choices_avoid_obvious_absolute_openings():
    obvious_openings = ("all ", "always ", "never ", "no pigeon", "only ", "pigeons cannot")

    assert all(
        not choice["text"].lower().startswith(obvious_openings)
        for choice in FALSE_CHOICES
    )


def test_photo_catalog_has_unique_attributed_images():
    assert len(PHOTOS) == 20
    assert len({photo["url"] for photo in PHOTOS}) == 20
    assert all(photo["title"] and photo["credit"] and photo["source"] for photo in PHOTOS)


def test_true_facts_include_extra_details():
    assert set(FACT_DETAILS) == set(FACTS)
    assert all(detail for detail in FACT_DETAILS.values())


def test_catalog_includes_one_hundred_additional_facts():
    assert len(FACTS) == 114
    assert len(FACT_DETAILS) == 114


def test_monet_picasso_detail_explains_training():
    fact = "Pigeons have been trained to tell the difference between paintings by artists such as Monet and Picasso."
    detail = FACT_DETAILS[fact]

    assert "Researchers trained pigeons with food rewards" in detail
    assert "not Monet or Picasso" in detail


def test_daily_choices_are_stable_for_a_date():
    day = date(2026, 5, 30)
    fact = FACTS[0]

    assert get_daily_choices(day, fact) == get_daily_choices(day, fact)


def test_home_page_renders():
    from app import app

    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Pigeon Quiz of the Day" in response.data
    assert b"Which one is today's pigeon fact?" in response.data
    assert b'aria-pressed="false"' in response.data
    assert b"Debug mode" in response.data
    assert b"Next fact" in response.data


def test_debug_mode_advances_to_next_fact():
    from app import app

    client = app.test_client()
    today_response = client.get("/")
    next_response = client.get("/?debug=1")

    assert today_response.status_code == 200
    assert next_response.status_code == 200
    assert today_response.data != next_response.data
    assert b"offset +1 days" in next_response.data
    assert b"<details class=\"debug-panel\" open>" in next_response.data


def test_invalid_debug_offset_falls_back_to_today():
    from app import app

    client = app.test_client()

    assert client.get("/?debug=invalid").data == client.get("/").data
