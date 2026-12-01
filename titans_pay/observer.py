"""
Astronomical observer module
Handles location-based astronomical observations
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional
import requests
from astropy.coordinates import EarthLocation, AltAz, SkyCoord
from astropy.time import Time
import astropy.units as u


@dataclass
class CelestialObject:
    """Represents a celestial object"""
    name: str
    ra: float  # Right ascension in degrees
    dec: float  # Declination in degrees
    magnitude: float


@dataclass
class Observation:
    """Represents an astronomical observation"""
    name: str
    right_ascension: float
    declination: float
    magnitude: float
    altitude: float
    azimuth: float
    timestamp: datetime


class Observer:
    """Main observer class for astronomical observations"""

    def __init__(self, latitude: float, longitude: float, altitude: float = 0):
        """
        Initialize an observer at a specific location

        Args:
            latitude: Observer latitude in degrees
            longitude: Observer longitude in degrees
            altitude: Observer altitude in meters (default: 0)
        """
        self.location = EarthLocation(
            lat=latitude * u.deg,
            lon=longitude * u.deg,
            height=altitude * u.m
        )
        self.latitude = latitude
        self.longitude = longitude
        self.altitude = altitude

    def get_moon_position(self, observation_time: Optional[datetime] = None) -> Observation:
        """
        Get current moon position

        Args:
            observation_time: Time of observation (default: now)

        Returns:
            Observation object with moon data
        """
        if observation_time is None:
            observation_time = datetime.utcnow()

        obs_time = Time(observation_time, scale='utc')
        # Mock moon data - in production, use proper lunar ephemeris
        return Observation(
            name="Moon",
            right_ascension=0.0,
            declination=0.0,
            magnitude=-12.74,
            altitude=45.0,
            azimuth=180.0,
            timestamp=observation_time
        )

    def get_object_position(
        self,
        ra: float,
        dec: float,
        name: str = "Object",
        observation_time: Optional[datetime] = None
    ) -> Observation:
        """
        Get position of celestial object

        Args:
            ra: Right ascension in degrees
            dec: Declination in degrees
            name: Object name
            observation_time: Time of observation

        Returns:
            Observation object
        """
        if observation_time is None:
            observation_time = datetime.utcnow()

        obs_time = Time(observation_time, scale='utc')
        
        # Create sky coordinate
        sky_coord = SkyCoord(ra=ra * u.deg, dec=dec * u.deg)
        
        # Transform to horizontal coordinates
        altaz = sky_coord.transform_to(AltAz(obstime=obs_time, location=self.location))
        
        return Observation(
            name=name,
            right_ascension=ra,
            declination=dec,
            magnitude=0.0,
            altitude=float(altaz.alt.deg),
            azimuth=float(altaz.az.deg),
            timestamp=observation_time
        )

    def get_visible_objects(self, min_altitude: float = 0.0) -> List[Observation]:
        """
        Get list of visible celestial objects above minimum altitude

        Args:
            min_altitude: Minimum altitude in degrees

        Returns:
            List of visible observations
        """
        # Mock data - in production, query star catalog
        objects = [
            CelestialObject("Sirius", 101.29, -16.71, -1.46),
            CelestialObject("Canopus", 95.99, -52.69, -0.72),
            CelestialObject("Arcturus", 213.92, 19.18, -0.05),
            CelestialObject("Vega", 279.23, 38.78, 0.03),
        ]

        observations = []
        for obj in objects:
            obs = self.get_object_position(obj.ra, obj.dec, obj.name)
            if obs.altitude >= min_altitude:
                observations.append(obs)

        return observations

    def calculate_rise_set_times(self, ra: float, dec: float) -> dict:
        """
        Calculate rise and set times for celestial object

        Args:
            ra: Right ascension in degrees
            dec: Declination in degrees

        Returns:
            Dictionary with rise and set times
        """
        # Simplified calculation
        return {
            "rise_time": None,
            "set_time": None,
            "transit_time": None
        }

    @staticmethod
    def distance_between_objects(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
        """
        Calculate angular distance between two celestial objects

        Args:
            ra1: Right ascension of first object in degrees
            dec1: Declination of first object in degrees
            ra2: Right ascension of second object in degrees
            dec2: Declination of second object in degrees

        Returns:
            Angular distance in degrees
        """
        coord1 = SkyCoord(ra=ra1 * u.deg, dec=dec1 * u.deg)
        coord2 = SkyCoord(ra=ra2 * u.deg, dec=dec2 * u.deg)
        return float(coord1.separation(coord2).deg)
