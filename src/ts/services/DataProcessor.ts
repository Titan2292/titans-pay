import { SkyData, CelestialObject } from './SkyObserverService';

export interface ProcessedData {
  timestamp: Date;
  observations: Observation[];
  summary: DataSummary;
}

export interface Observation {
  name: string;
  rightAscension: number;
  declination: number;
  magnitude: number;
  altitude: number;
  azimuth: number;
}

export interface DataSummary {
  totalObjects: number;
  brightestObject: string;
  averageMagnitude: number;
}

/**
 * Data processing service for astronomical observations
 */
export class DataProcessor {
  /**
   * Process raw sky data
   */
  processData(rawData: SkyData): ProcessedData {
    const observations = this.transformCelestialObjects(rawData.objects);
    const summary = this.generateSummary(observations);

    return {
      timestamp: rawData.timestamp || new Date(),
      observations,
      summary,
    };
  }

  /**
   * Transform celestial objects to observations
   */
  private transformCelestialObjects(objects: CelestialObject[]): Observation[] {
    return objects.map((obj) => ({
      name: obj.name,
      rightAscension: obj.ra,
      declination: obj.dec,
      magnitude: obj.magnitude,
      altitude: this.calculateAltitude(obj.dec),
      azimuth: this.calculateAzimuth(obj.ra),
    }));
  }

  /**
   * Calculate altitude from declination (simplified)
   */
  private calculateAltitude(declination: number): number {
    return Math.sin((declination * Math.PI) / 180) * 90;
  }

  /**
   * Calculate azimuth from right ascension (simplified)
   */
  private calculateAzimuth(rightAscension: number): number {
    return (rightAscension * 360) / 24;
  }

  /**
   * Generate summary statistics
   */
  private generateSummary(observations: Observation[]): DataSummary {
    if (observations.length === 0) {
      return {
        totalObjects: 0,
        brightestObject: 'N/A',
        averageMagnitude: 0,
      };
    }

    const brightestObject = observations.reduce((prev, current) =>
      prev.magnitude < current.magnitude ? prev : current
    );

    const averageMagnitude =
      observations.reduce((sum, obs) => sum + obs.magnitude, 0) / observations.length;

    return {
      totalObjects: observations.length,
      brightestObject: brightestObject.name,
      averageMagnitude: parseFloat(averageMagnitude.toFixed(2)),
    };
  }

  /**
   * Filter observations by magnitude
   */
  filterByMagnitude(observations: Observation[], maxMagnitude: number): Observation[] {
    return observations.filter((obs) => obs.magnitude <= maxMagnitude);
  }

  /**
   * Sort observations by magnitude
   */
  sortByMagnitude(observations: Observation[]): Observation[] {
    return [...observations].sort((a, b) => a.magnitude - b.magnitude);
  }
}
