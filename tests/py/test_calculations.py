"""
Tests for the calculations module
"""

import pytest
import math
from skymoonscope.calculations import AstronomicalCalculations


class TestAstronomicalCalculations:
    """Test cases for AstronomicalCalculations class"""

    def test_degrees_to_radians(self):
        """Test degree to radian conversion"""
        assert AstronomicalCalculations.degrees_to_radians(0) == 0
        assert AstronomicalCalculations.degrees_to_radians(180) == pytest.approx(math.pi)
        assert AstronomicalCalculations.degrees_to_radians(360) == pytest.approx(2 * math.pi)

    def test_radians_to_degrees(self):
        """Test radian to degree conversion"""
        assert AstronomicalCalculations.radians_to_degrees(0) == 0
        assert AstronomicalCalculations.radians_to_degrees(math.pi) == pytest.approx(180)
        assert AstronomicalCalculations.radians_to_degrees(2 * math.pi) == pytest.approx(360)

    def test_angular_distance_same_point(self):
        """Test angular distance between same points"""
        distance = AstronomicalCalculations.angular_distance(0, 0, 0, 0)
        assert distance == pytest.approx(0, abs=1e-6)

    def test_angular_distance_90_degrees(self):
        """Test angular distance for 90 degrees"""
        distance = AstronomicalCalculations.angular_distance(0, 0, 90, 0)
        assert distance == pytest.approx(90, abs=1e-6)

    def test_equatorial_to_horizontal(self):
        """Test equatorial to horizontal coordinate conversion"""
        altitude, azimuth = AstronomicalCalculations.equatorial_to_horizontal(
            ra=0, dec=0, hour_angle=0, latitude=45
        )
        assert altitude == pytest.approx(45, abs=1e-2)
        assert isinstance(azimuth, float)

    def test_parallactic_angle(self):
        """Test parallactic angle calculation"""
        angle = AstronomicalCalculations.parallactic_angle(
            ra=0, dec=0, hour_angle=0, latitude=45
        )
        assert isinstance(angle, float)

    def test_airmass_at_zenith(self):
        """Test airmass at zenith"""
        airmass = AstronomicalCalculations.airmass(90)
        assert airmass == pytest.approx(1.0, abs=0.01)

    def test_airmass_at_horizon(self):
        """Test airmass at horizon"""
        airmass = AstronomicalCalculations.airmass(0)
        assert airmass > 30  # Should be very large at horizon

    def test_airmass_below_horizon(self):
        """Test airmass below horizon"""
        airmass = AstronomicalCalculations.airmass(-10)
        assert airmass == float('inf')

    def test_precession_correction(self):
        """Test precession correction"""
        ra_original = 100.0
        dec_original = 50.0
        ra_corrected, dec_corrected = AstronomicalCalculations.precession(
            ra=ra_original, dec=dec_original, epoch_from=2000.0, epoch_to=2050.0
        )
        
        # Coordinates should change but not dramatically
        assert abs(ra_corrected - ra_original) < 1.0
        assert abs(dec_corrected - dec_original) < 1.0

    def test_proper_motion_correction(self):
        """Test proper motion correction"""
        ra_original = 100.0
        dec_original = 50.0
        ra_corrected, dec_corrected = AstronomicalCalculations.proper_motion_correction(
            ra=ra_original,
            dec=dec_original,
            pm_ra=100,  # 100 arcsec/year
            pm_dec=50,  # 50 arcsec/year
            years=10
        )
        
        # Coordinates should change with proper motion
        assert ra_corrected != ra_original
        assert dec_corrected != dec_original
