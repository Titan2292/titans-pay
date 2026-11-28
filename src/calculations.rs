/// Astronomical calculations module
/// Provides core mathematics for celestial mechanics

use std::f64::consts::PI;

pub struct AstronomicalCalculations;

impl AstronomicalCalculations {
    /// Convert degrees to radians
    pub fn degrees_to_radians(degrees: f64) -> f64 {
        degrees * PI / 180.0
    }

    /// Convert radians to degrees
    pub fn radians_to_degrees(radians: f64) -> f64 {
        radians * 180.0 / PI
    }

    /// Calculate angular distance between two celestial objects
    /// Uses spherical law of cosines
    pub fn angular_distance(ra1: f64, dec1: f64, ra2: f64, dec2: f64) -> f64 {
        let ra1_rad = Self::degrees_to_radians(ra1);
        let dec1_rad = Self::degrees_to_radians(dec1);
        let ra2_rad = Self::degrees_to_radians(ra2);
        let dec2_rad = Self::degrees_to_radians(dec2);

        (dec1_rad.sin() * dec2_rad.sin()
            + dec1_rad.cos() * dec2_rad.cos() * (ra1_rad - ra2_rad).cos())
        .acos()
    }

    /// Convert equatorial coordinates to horizontal coordinates
    pub fn equatorial_to_horizontal(
        ra: f64,
        dec: f64,
        hour_angle: f64,
        latitude: f64,
    ) -> (f64, f64) {
        let ha_rad = Self::degrees_to_radians(hour_angle);
        let dec_rad = Self::degrees_to_radians(dec);
        let lat_rad = Self::degrees_to_radians(latitude);

        let alt_rad = (dec_rad.sin() * lat_rad.sin()
            + dec_rad.cos() * lat_rad.cos() * ha_rad.cos())
        .asin();

        let az_rad = (ha_rad.sin() / (alt_rad.cos() * lat_rad.cos() - dec_rad.tan() * lat_rad.sin()))
            .atan2(1.0);

        (
            Self::radians_to_degrees(alt_rad),
            Self::radians_to_degrees(az_rad),
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_degree_radian_conversion() {
        let degrees = 180.0;
        let radians = AstronomicalCalculations::degrees_to_radians(degrees);
        assert!((radians - PI).abs() < 0.0001);
    }

    #[test]
    fn test_radian_degree_conversion() {
        let radians = PI;
        let degrees = AstronomicalCalculations::radians_to_degrees(radians);
        assert!((degrees - 180.0).abs() < 0.0001);
    }

    #[test]
    fn test_angular_distance() {
        // Same point should have 0 distance
        let distance = AstronomicalCalculations::angular_distance(0.0, 0.0, 0.0, 0.0);
        assert!(distance.abs() < 0.0001);
    }
}
