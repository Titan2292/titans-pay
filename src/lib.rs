//! Titans-Pay Rust Library
//! Core performance-critical payment processing

pub mod observer;
pub mod calculations;

pub use observer::SkyObserver;
pub use calculations::AstronomicalCalculations;

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_library_loads() {
        assert!(true);
    }
}
