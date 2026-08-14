from playwright.sync_api import expect
from pages.favourites import Favourites
import pytest

@pytest.fixture(autouse=True)
def clean_favourites(logged):
    fav = Favourites(logged)
    fav.clear_favourites()


def test_add(logged):
    fav = Favourites(logged)
    added_product = fav.AddToFavourites()
    expect(fav.page.locator('[role="alert"]')).to_have_text('Product added to your favorites list.')
    fav.goto_favourites()
    products = fav.get_fav_names()
    assert added_product in products


def test_clear_fav(logged):
    fav = Favourites(logged)
    fav.clear_favourites()

    fav.AddToFavourites(index=0)
    fav.AddToFavourites(index=1)

    fav.clear_favourites()

    fav.goto_favourites()
    remaining = fav.get_fav_names()
    assert remaining == []


def test_add_multiple(logged):
    fav = Favourites(logged)
    added_products = []

    for i in range(3):
        product = fav.AddToFavourites(index=i)
        added_products.append(product)

    fav.goto_favourites()
    prod_in_list = fav.get_fav_names()

    for product in added_products:
        assert product in prod_in_list











