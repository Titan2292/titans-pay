use serde::{Deserialize, Serialize};
use chrono::{DateTime, Utc};

/// Represents astronomical observer data
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct SkyObserver {
    pub latitude: f64,
    pub longitude: f64,
    pub altitude: f64,
    pub timezone: String,
}

#[derive(Debug, Serialize, Deserialize)]
pub struct SkyData {
    pub timestamp: DateTime<Utc>,
    pub objects: Vec<CelestialObject>,
}

#[derive(Debug, Serialize, Deserialize)]
pub struct CelestialObject {
    pub name: String,
    pub ra: f64,  // Right ascension in degrees
    pub dec: f64, // Declination in degrees
    pub magnitude: f64,
}

impl SkyObserver {
    pub fn new(latitude: f64, longitude: f64, altitude: f64) -> Self {
        Self {
            latitude,
            longitude,
            altitude,
            timezone: "UTC".to_string(),
        }
    }

    /// Get current sky data
    pub fn get_sky_data(&self) -> SkyData {
        SkyData {
            timestamp: Utc::now(),
            objects: vec![],
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_observer_creation() {
        let observer = SkyObserver::new(40.7128, -74.0060, 10.0);
        assert_eq!(observer.latitude, 40.7128);
        assert_eq!(observer.longitude, -74.0060);
    }
}
