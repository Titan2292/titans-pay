import { SkyObserverService } from './services/SkyObserverService';
import { DataProcessor } from './services/DataProcessor';

/**
 * Main entry point for SkyMoonScope application
 */

export interface AstronomicalData {
  timestamp: Date;
  observations: Observation[];
}

export interface Observation {
  name: string;
  rightAscension: number;
  declination: number;
  magnitude: number;
  altitude: number;
  azimuth: number;
}

class SkyMoonScope {
  private skyObserver: SkyObserverService;
  private dataProcessor: DataProcessor;

  constructor() {
    this.skyObserver = new SkyObserverService();
    this.dataProcessor = new DataProcessor();
  }

  async observeSky(latitude: number, longitude: number): Promise<AstronomicalData> {
    const data = await this.skyObserver.observeLocation(latitude, longitude);
    return this.dataProcessor.processData(data);
  }

  async trackMoon(): Promise<Observation | null> {
    return this.skyObserver.getMoonData();
  }

  async trackObject(objectName: string): Promise<Observation | null> {
    return this.skyObserver.getObjectData(objectName);
  }
}

export { SkyMoonScope, SkyObserverService, DataProcessor };
export default SkyMoonScope;
