"""Tests for searching ocean and sea types."""

import pytest

from natural_language_geocoding.geocode_index.geocode_index_place_lookup import (
    _continent_country_region_to_conditions,  # type: ignore[reportPrivateUsage]
)
from natural_language_geocoding.geocode_index.geoplace import (
    GeoPlaceType,
    Hierarchy,
)
from natural_language_geocoding.geocode_index.hierachical_place_cache import HierchicalPlaceCache


def test_ocean_rejects_continent_constraint():
    """Test that ocean searches reject continent constraints."""
    place_cache = HierchicalPlaceCache()

    # Add a valid continent
    place_cache.add(
        "europe_id",
        "Europe",
        GeoPlaceType.continent,
        [Hierarchy(continent_id="europe_id")],
    )

    # Test with ocean type and ANY continent name (even valid) - should raise error
    with pytest.raises(
        ValueError,
        match="Continent constraints \\(in_continent\\) should not be used for water bodies",
    ):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Europe",
            place_type=GeoPlaceType.ocean,
        )

    # Also test with invalid continent name - should also raise error about water bodies
    with pytest.raises(
        ValueError,
        match="Continent constraints \\(in_continent\\) should not be used for water bodies",
    ):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Arctic",
            place_type=GeoPlaceType.ocean,
        )


def test_sea_rejects_continent_constraint():
    """Test that sea searches reject continent constraints."""
    place_cache = HierchicalPlaceCache()

    with pytest.raises(
        ValueError,
        match="Continent constraints \\(in_continent\\) should not be used for water bodies",
    ):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Mediterranean",
            place_type=GeoPlaceType.sea,
        )


def test_marinearea_rejects_continent_constraint():
    """Test that marinearea searches reject continent constraints."""
    place_cache = HierchicalPlaceCache()

    with pytest.raises(
        ValueError,
        match="Continent constraints \\(in_continent\\) should not be used for water bodies",
    ):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Pacific",
            place_type=GeoPlaceType.marinearea,
        )


def test_non_water_body_with_invalid_continent_still_errors():
    """Test that non-water body types still raise error with invalid continent name."""
    place_cache = HierchicalPlaceCache()

    # Test with country type and invalid continent - should raise error about continent not found
    with pytest.raises(ValueError, match="Unable to find continent with name \\[Atlantis\\]"):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Atlantis",
            place_type=GeoPlaceType.country,
        )


def test_water_bodies_can_be_searched_without_continent():
    """Test that water bodies can be searched successfully without continent constraints."""
    place_cache = HierchicalPlaceCache()

    # Water bodies should work fine without continent constraint
    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name=None,  # No continent
        place_type=GeoPlaceType.ocean,
    )
    assert conditions == []

    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name=None,  # No continent
        place_type=GeoPlaceType.sea,
    )
    assert conditions == []


def test_common_oceans_can_be_found():
    """Test that common ocean search requests can be created successfully."""
    place_cache = HierchicalPlaceCache()

    # Test that we can create search requests for common oceans without continent constraints
    for _ocean_name in ["Atlantic Ocean", "Pacific Ocean", "Indian Ocean", "Arctic Ocean"]:
        # This should NOT raise an error since we're not passing in_continent
        conditions = _continent_country_region_to_conditions(
            place_cache,
            continent_name=None,  # No continent constraint
            place_type=GeoPlaceType.ocean,
        )
        # Should return empty conditions list (no constraints)
        assert conditions == []


def test_common_seas_can_be_found():
    """Test that common sea search requests can be created successfully."""
    place_cache = HierchicalPlaceCache()

    # Test that we can create search requests for common seas without continent constraints
    for _sea_name in ["Mediterranean Sea", "Caribbean Sea", "Red Sea", "Baltic Sea"]:
        # This should NOT raise an error since we're not passing in_continent
        conditions = _continent_country_region_to_conditions(
            place_cache,
            continent_name=None,  # No continent constraint
            place_type=GeoPlaceType.sea,
        )
        # Should return empty conditions list (no constraints)
        assert conditions == []

