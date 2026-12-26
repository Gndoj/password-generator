import pytest

from PasswordGenerator import create_app
from PasswordGenerator_BLL import GROUPS, generate
from PasswordGenerator_Common import ValidationError


@pytest.mark.parametrize("length", [8, 16, 128])
def test_length_and_all_groups(length):
    password, _ = generate(length, list(GROUPS))
    assert len(password) == length
    assert all(set(password) & set(g) for g in GROUPS.values())


def test_only_selected_type():
    assert generate(20, ["numbers"])[0].isdigit()


@pytest.mark.parametrize("length,types", [(7, ["numbers"]), (129, ["numbers"]), ("16", ["numbers"]),
                                          (16, []), (16, ["emoji"]), (16, [{}]), (16, None)])
def test_invalid(length, types):
    with pytest.raises(ValidationError):
        generate(length, types)


def test_api():
    client = create_app().test_client()
    response = client.post("/api/generate", json={"length": 16, "types": ["lowercase"]})
    assert response.status_code == 200
    assert response.headers["Cache-Control"] == "no-store"
    assert client.post("/api/generate", json=[1]).status_code == 400
    assert client.get("/").status_code == 200
