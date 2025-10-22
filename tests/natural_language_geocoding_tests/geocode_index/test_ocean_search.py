"""Tests for searching ocean and sea types with invalid continent constraints."""

import pytest

from natural_language_geocoding.geocode_index.geocode_index_place_lookup import (
    _continent_country_region_to_conditions,  # type: ignore[reportPrivateUsage]
)
from natural_language_geocoding.geocode_index.geoplace import (
    GeoPlaceType,
    Hierarchy,
)
from natural_language_geocoding.geocode_index.hierachical_place_cache import HierchicalPlaceCache


def test_ocean_with_invalid_continent_name():
    """Test that ocean search with invalid continent name doesn't raise error."""
    place_cache = HierchicalPlaceCache()

    # Add a valid continent for comparison
    place_cache.add(
        "europe_id",
        "Europe",
        GeoPlaceType.continent,
        [Hierarchy(continent_id="europe_id")],
    )

    # Test with ocean type and invalid continent - should not raise error
    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name="Arctic",
        place_type=GeoPlaceType.ocean,
    )
    # Should return empty conditions list since Arctic is not a valid continent
    # and we're searching for an ocean
    assert conditions == []


def test_sea_with_invalid_continent_name():
    """Test that sea search with invalid continent name doesn't raise error."""
    place_cache = HierchicalPlaceCache()

    # Test with sea type and invalid continent - should not raise error
    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name="Arctic",
        place_type=GeoPlaceType.sea,
    )
    assert conditions == []


def test_marinearea_with_invalid_continent_name():
    """Test that marinearea search with invalid continent name doesn't raise error."""
    place_cache = HierchicalPlaceCache()

    # Test with marinearea type and invalid continent - should not raise error
    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name="Arctic",
        place_type=GeoPlaceType.marinearea,
    )
    assert conditions == []


def test_non_ocean_with_invalid_continent_name():
    """Test that non-ocean types still raise error with invalid continent name."""
    place_cache = HierchicalPlaceCache()

    # Test with country type and invalid continent - should raise error
    with pytest.raises(ValueError, match="Unable to find continent with name \\[Arctic\\]"):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Arctic",
            place_type=GeoPlaceType.country,
        )

    # Test with locality type and invalid continent - should raise error
    with pytest.raises(ValueError, match="Unable to find continent with name \\[Atlantis\\]"):
        _continent_country_region_to_conditions(
            place_cache,
            continent_name="Atlantis",
            place_type=GeoPlaceType.locality,
        )


def test_ocean_with_valid_continent_name():
    """Test that ocean search with valid continent name works correctly."""
    place_cache = HierchicalPlaceCache()

    # Add a valid continent
    place_cache.add(
        "europe_id",
        "Europe",
        GeoPlaceType.continent,
        [Hierarchy(continent_id="europe_id")],
    )

    # Test with ocean type and valid continent - should add constraint
    conditions = _continent_country_region_to_conditions(
        place_cache,
        continent_name="Europe",
        place_type=GeoPlaceType.ocean,
    )
    # Should return one condition for the continent
    assert len(conditions) == 1
