/**
 * SkyMoonScope JavaScript Utilities
 * Provides lightweight utilities for browser and Node.js environments
 */

/**
 * Convert degrees to radians
 * @param {number} degrees - Angle in degrees
 * @returns {number} Angle in radians
 */
function degreesToRadians(degrees) {
  return (degrees * Math.PI) / 180;
}

/**
 * Convert radians to degrees
 * @param {number} radians - Angle in radians
 * @returns {number} Angle in degrees
 */
function radiansToDegrees(radians) {
  return (radians * 180) / Math.PI;
}

/**
 * Calculate great circle distance between two points
 * Uses Haversine formula
 * @param {number} lat1 - Latitude of first point in degrees
 * @param {number} lon1 - Longitude of first point in degrees
 * @param {number} lat2 - Latitude of second point in degrees
 * @param {number} lon2 - Longitude of second point in degrees
 * @returns {number} Distance in kilometers
 */
function calculateDistance(lat1, lon1, lat2, lon2) {
  const R = 6371; // Earth's radius in kilometers
  const dLat = degreesToRadians(lat2 - lat1);
  const dLon = degreesToRadians(lon2 - lon1);

  const a = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
            Math.cos(degreesToRadians(lat1)) * Math.cos(degreesToRadians(lat2)) *
            Math.sin(dLon / 2) * Math.sin(dLon / 2);

  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return R * c;
}

/**
 * Format astronomical coordinates
 * @param {number} ra - Right ascension in degrees
 * @param {number} dec - Declination in degrees
 * @returns {object} Formatted coordinates
 */
function formatCoordinates(ra, dec) {
  const raHours = ra / 15;
  const raHour = Math.floor(raHours);
  const raMinute = Math.floor((raHours - raHour) * 60);
  const raSecond = ((raHours - raHour) * 60 - raMinute) * 60;

  const decSign = dec >= 0 ? '+' : '-';
  const decDegree = Math.floor(Math.abs(dec));
  const decMinute = Math.floor((Math.abs(dec) - decDegree) * 60);
  const decSecond = ((Math.abs(dec) - decDegree) * 60 - decMinute) * 60;

  return {
    ra: `${raHour}h ${raMinute}m ${raSecond.toFixed(1)}s`,
    dec: `${decSign}${decDegree}° ${decMinute}' ${decSecond.toFixed(1)}"`,
  };
}

/**
 * Parse ISO 8601 date string to Date object
 * @param {string} dateString - ISO 8601 date string
 * @returns {Date} Date object
 */
function parseAstronomicalDate(dateString) {
  return new Date(dateString);
}

/**
 * Calculate Julian Date from Date object
 * @param {Date} date - JavaScript Date object
 * @returns {number} Julian Date
 */
function calculateJulianDate(date) {
  const a = Math.floor((14 - (date.getMonth() + 1)) / 12);
  const y = date.getFullYear() + 4800 - a;
  const m = (date.getMonth() + 1) + 12 * a - 3;

  return date.getDate() +
         Math.floor((153 * m + 2) / 5) +
         365 * y +
         Math.floor(y / 4) -
         Math.floor(y / 100) +
         Math.floor(y / 400) -
         32045;
}

/**
 * Validate magnitude value
 * @param {number} magnitude - Magnitude value
 * @returns {boolean} True if valid magnitude
 */
function isValidMagnitude(magnitude) {
  return typeof magnitude === 'number' && magnitude >= -32 && magnitude <= 32;
}

module.exports = {
  degreesToRadians,
  radiansToDegrees,
  calculateDistance,
  formatCoordinates,
  parseAstronomicalDate,
  calculateJulianDate,
  isValidMagnitude,
};
