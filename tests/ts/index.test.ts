import SkyMoonScope from '../../src/ts/index';
import { SkyObserverService } from '../../src/ts/services/SkyObserverService';
import { DataProcessor } from '../../src/ts/services/DataProcessor';

describe('SkyMoonScope', () => {
  it('should create an instance', () => {
    const scope = new SkyMoonScope();
    expect(scope).toBeDefined();
  });

  it('should have all required methods', () => {
    const scope = new SkyMoonScope();
    expect(scope.observeSky).toBeDefined();
    expect(scope.trackMoon).toBeDefined();
    expect(scope.trackObject).toBeDefined();
  });
});

describe('SkyObserverService', () => {
  let service: SkyObserverService;

  beforeEach(() => {
    service = new SkyObserverService();
  });

  it('should create a service instance', () => {
    expect(service).toBeDefined();
  });

  it('should handle errors gracefully', async () => {
    const moon = await service.getMoonData();
    expect(moon).toBeNull();
  });
});

describe('DataProcessor', () => {
  let processor: DataProcessor;

  beforeEach(() => {
    processor = new DataProcessor();
  });

  it('should create a processor instance', () => {
    expect(processor).toBeDefined();
  });

  it('should handle empty data', () => {
    const result = processor.processData({
      timestamp: new Date(),
      objects: [],
    });
    expect(result.observations).toHaveLength(0);
    expect(result.summary.totalObjects).toBe(0);
  });

  it('should process celestial objects', () => {
    const result = processor.processData({
      timestamp: new Date(),
      objects: [
        { name: 'Sirius', ra: 101.29, dec: -16.71, magnitude: -1.46 },
        { name: 'Canopus', ra: 95.99, dec: -52.69, magnitude: -0.72 },
      ],
    });

    expect(result.observations).toHaveLength(2);
    expect(result.summary.totalObjects).toBe(2);
    expect(result.summary.brightestObject).toBe('Sirius');
  });

  it('should filter by magnitude', () => {
    const observations = [
      {
        name: 'Star1',
        rightAscension: 0,
        declination: 0,
        magnitude: 1.0,
        altitude: 45,
        azimuth: 180,
      },
      {
        name: 'Star2',
        rightAscension: 0,
        declination: 0,
        magnitude: 5.0,
        altitude: 45,
        azimuth: 180,
      },
    ];

    const filtered = processor.filterByMagnitude(observations, 3.0);
    expect(filtered).toHaveLength(1);
    expect(filtered[0].name).toBe('Star1');
  });
});
