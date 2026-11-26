import pytest
import handlers


def test_create_archer_hero():
    hero = handlers.create_hero("Робін", "Archer")
    assert hero["name"] == "Робін"
    assert hero["class"] == "Archer"
    assert 80 <= hero["hp"] <= 110
    assert 20 <= hero["attack"] <= 30
    assert hero["potions"] == 2


def test_create_invalid_class():
    with pytest.raises(ValueError):
        handlers.create_hero("Тест", "Ninja")


def test_heal_hero():
    hero = handlers.create_hero("Робін", "Archer")
    hero["hp"] = 25
    result = handlers.heal_hero(hero)
    assert hero["hp"] == 60
    assert hero["potions"] == 1
    assert "+35 HP" in result
