import axios, { AxiosInstance } from 'axios';

export interface SkyData {
  timestamp: Date;
  objects: CelestialObject[];
}

export interface CelestialObject {
  name: string;
  ra: number;
  dec: number;
  magnitude: number;
}

export interface Observation {
  name: string;
  rightAscension: number;
  declination: number;
  magnitude: number;
  altitude: number;
  azimuth: number;
}

/**
 * Service for observing and fetching astronomical data
 */
export class SkyObserverService {
  private client: AxiosInstance;
  private baseURL: string;

  constructor(baseURL: string = 'https://api.example.com') {
    this.baseURL = baseURL;
    this.client = axios.create({
      baseURL: this.baseURL,
      timeout: 5000,
    });
  }

  /**
   * Observe location and get sky data
   */
  async observeLocation(latitude: number, longitude: number): Promise<SkyData> {
    try {
      const response = await this.client.get('/sky/observe', {
        params: {
          lat: latitude,
          lon: longitude,
        },
      });
      return response.data;
    } catch (error) {
      console.error('Error observing location:', error);
      throw error;
    }
  }

  /**
   * Get current moon data
   */
  async getMoonData(): Promise<Observation | null> {
    try {
      const response = await this.client.get('/celestial/moon');
      return response.data;
    } catch (error) {
      console.error('Error fetching moon data:', error);
      return null;
    }
  }

  /**
   * Get data for a specific celestial object
   */
  async getObjectData(objectName: string): Promise<Observation | null> {
    try {
      const response = await this.client.get(`/celestial/objects/${objectName}`);
      return response.data;
    } catch (error) {
      console.error(`Error fetching data for ${objectName}:`, error);
      return null;
    }
  }

  /**
   * Get visible planets for a location
   */
  async getVisiblePlanets(latitude: number, longitude: number): Promise<CelestialObject[]> {
    try {
      const response = await this.client.get('/sky/planets', {
        params: {
          lat: latitude,
          lon: longitude,
        },
      });
      return response.data;
    } catch (error) {
      console.error('Error fetching visible planets:', error);
      return [];
    }
  }
}
