"""
Astronomical calculations module
Provides mathematical functions for astronomy
"""

import math
from typing import Tuple
import numpy as np
from astropy.coordinates import SkyCoord, EarthLocation, AltAz
from astropy.time import Time
import astropy.units as u


class AstronomicalCalculations:
    """Collection of astronomical calculation methods"""

    @staticmethod
    def degrees_to_radians(degrees: float) -> float:
        """Convert degrees to radians"""
        return math.radians(degrees)

    @staticmethod
    def radians_to_degrees(radians: float) -> float:
        """Convert radians to degrees"""
        return math.degrees(radians)

    @staticmethod
    def angular_distance(
        ra1: float,
        dec1: float,
        ra2: float,
        dec2: float
    ) -> float:
        """
        Calculate angular distance between two celestial objects
        Uses spherical law of cosines

        Args:
            ra1: Right ascension of first object in degrees
            dec1: Declination of first object in degrees
            ra2: Right ascension of second object in degrees
            dec2: Declination of second object in degrees

        Returns:
            Angular distance in degrees
        """
        ra1_rad = math.radians(ra1)
        dec1_rad = math.radians(dec1)
        ra2_rad = math.radians(ra2)
        dec2_rad = math.radians(dec2)

        cos_angle = (math.sin(dec1_rad) * math.sin(dec2_rad) +
                     math.cos(dec1_rad) * math.cos(dec2_rad) * math.cos(ra1_rad - ra2_rad))

        # Clamp to [-1, 1] to avoid numerical errors
        cos_angle = max(-1, min(1, cos_angle))
        
        return math.degrees(math.acos(cos_angle))

    @staticmethod
    def equatorial_to_horizontal(
        ra: float,
        dec: float,
        hour_angle: float,
        latitude: float
    ) -> Tuple[float, float]:
        """
        Convert equatorial coordinates to horizontal coordinates

        Args:
            ra: Right ascension in degrees (not used directly, hour_angle is used)
            dec: Declination in degrees
            hour_angle: Hour angle in degrees
            latitude: Observer latitude in degrees

        Returns:
            Tuple of (altitude, azimuth) in degrees
        """
        ha_rad = math.radians(hour_angle)
        dec_rad = math.radians(dec)
        lat_rad = math.radians(latitude)

        # Calculate altitude
        sin_alt = (math.sin(dec_rad) * math.sin(lat_rad) +
                   math.cos(dec_rad) * math.cos(lat_rad) * math.cos(ha_rad))
        altitude = math.degrees(math.asin(sin_alt))

        # Calculate azimuth
        y = math.sin(ha_rad)
        x = (math.cos(ha_rad) * math.sin(lat_rad) -
             math.tan(dec_rad) * math.cos(lat_rad))
        azimuth = math.degrees(math.atan2(y, x))
        
        # Normalize azimuth to [0, 360)
        azimuth = azimuth % 360

        return altitude, azimuth

    @staticmethod
    def parallactic_angle(
        ra: float,
        dec: float,
        hour_angle: float,
        latitude: float
    ) -> float:
        """
        Calculate parallactic angle

        Args:
            ra: Right ascension in degrees
            dec: Declination in degrees
            hour_angle: Hour angle in degrees
            latitude: Observer latitude in degrees

        Returns:
            Parallactic angle in degrees
        """
        ha_rad = math.radians(hour_angle)
        lat_rad = math.radians(latitude)
        dec_rad = math.radians(dec)

        numerator = math.sin(ha_rad)
        denominator = (math.tan(lat_rad) * math.cos(dec_rad) -
                      math.sin(dec_rad) * math.cos(ha_rad))

        return math.degrees(math.atan2(numerator, denominator))

    @staticmethod
    def airmass(altitude: float) -> float:
        """
        Calculate airmass (atmosphere thickness in observing direction)

        Args:
            altitude: Altitude angle in degrees

        Returns:
            Airmass value (minimum 1.0 at zenith)
        """
        if altitude <= 0:
            return float('inf')

        alt_rad = math.radians(altitude)
        # Kasten and Czeplak formula
        return 1.0 / (math.cos(math.pi / 2 - alt_rad) +
                     0.50572 * (96.07995 - altitude) ** (-1.6364))

    @staticmethod
    def precession(
        ra: float,
        dec: float,
        epoch_from: float,
        epoch_to: float
    ) -> Tuple[float, float]:
        """
        Calculate precession correction between epochs

        Args:
            ra: Right ascension in degrees
            dec: Declination in degrees
            epoch_from: Starting epoch (e.g., 2000.0)
            epoch_to: Target epoch (e.g., 2050.0)

        Returns:
            Tuple of (corrected_ra, corrected_dec) in degrees
        """
        # Simplified precession model
        # In production, use SOFA library
        T = (epoch_from - 2000.0) / 100.0
        T_prime = (epoch_to - epoch_from) / 100.0

        m = (1.2812323e-6 + (1.60e-8) * T) * T_prime
        n = (5.5091e-7 - (2.3e-8) * T) * T_prime

        ra_corr = ra + (m + n * math.sin(math.radians(ra)) * math.tan(math.radians(dec)))
        dec_corr = dec + (n * math.cos(math.radians(ra)))

        return ra_corr, dec_corr

    @staticmethod
    def proper_motion_correction(
        ra: float,
        dec: float,
        pm_ra: float,
        pm_dec: float,
        years: float
    ) -> Tuple[float, float]:
        """
        Apply proper motion correction

        Args:
            ra: Right ascension in degrees
            dec: Declination in degrees
            pm_ra: Proper motion in RA (arcsec/year)
            pm_dec: Proper motion in Dec (arcsec/year)
            years: Number of years to advance

        Returns:
            Tuple of (corrected_ra, corrected_dec)
        """
        # Convert proper motions from arcsec/year to degrees/year
        pm_ra_deg = pm_ra / 3600.0
        pm_dec_deg = pm_dec / 3600.0

        new_ra = ra + (pm_ra_deg * years) / math.cos(math.radians(dec))
        new_dec = dec + (pm_dec_deg * years)

        return new_ra % 360, new_dec
