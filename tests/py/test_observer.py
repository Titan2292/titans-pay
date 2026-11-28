"""
Tests for the observer module
"""

import pytest
from datetime import datetime
from skymoonscope.observer import Observer, Observation


class TestObserver:
    """Test cases for Observer class"""

    @pytest.fixture
    def observer(self):
        """Create an observer instance for testing"""
        return Observer(latitude=40.7128, longitude=-74.0060, altitude=10)

    def test_observer_initialization(self, observer):
        """Test observer initialization"""
        assert observer.latitude == 40.7128
        assert observer.longitude == -74.0060
        assert observer.altitude == 10

    def test_get_moon_position(self, observer):
        """Test getting moon position"""
        obs = observer.get_moon_position()
        assert obs.name == "Moon"
        assert obs.magnitude == -12.74
        assert isinstance(obs, Observation)

    def test_get_object_position(self, observer):
        """Test getting celestial object position"""
        obs = observer.get_object_position(ra=0.0, dec=0.0, name="TestStar")
        assert obs.name == "TestStar"
        assert obs.right_ascension == 0.0
        assert obs.declination == 0.0

    def test_get_visible_objects(self, observer):
        """Test getting visible objects"""
        objects = observer.get_visible_objects(min_altitude=0.0)
        assert isinstance(objects, list)

    def test_distance_between_objects(self):
        """Test angular distance calculation"""
        distance = Observer.distance_between_objects(0.0, 0.0, 1.0, 1.0)
        assert distance > 0
        assert distance < 2  # Should be ~1.4 degrees

    def test_distance_same_object(self):
        """Test distance between same object"""
        distance = Observer.distance_between_objects(0.0, 0.0, 0.0, 0.0)
        assert distance == pytest.approx(0.0, abs=1e-6)
