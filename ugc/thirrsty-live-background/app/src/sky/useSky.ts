import { useEffect, useState } from 'react';
import { AppState } from 'react-native';
import * as Location from 'expo-location';
import { moonPhase, pickByClock, pickScene, SkyScene } from './skyRules';

export type Sky = { scene: SkyScene; phase: number; south: boolean };
type Weather = { text: string | null; at: number; key: string };

const WEATHER_EVERY = 30 * 60 * 1000;
const CHECK_EVERY = 5 * 60 * 1000;
const OBSERVATION_MAX_AGE = 3 * 60 * 60 * 1000;

const now = new Date();
let sky: Sky = { scene: pickByClock(now), phase: moonPhase(now), south: false };
let weather: Weather = { text: null, at: 0, key: '' };
let stations: { key: string; ids: string[] } = { key: '', ids: [] };
let running: Promise<void> | null = null;
let timer: ReturnType<typeof setInterval> | null = null;
const listeners = new Set<(s: Sky) => void>();

async function getJson(url: string) {
  const stop = new AbortController();
  const t = setTimeout(() => stop.abort(), 10000);
  try {
    const r = await fetch(url, { headers: { Accept: 'application/geo+json' }, signal: stop.signal });
    return r.ok ? await r.json() : null;
  } catch {
    return null;
  } finally {
    clearTimeout(t);
  }
}

// National Weather Service: free, no key, US only. Coordinates are rounded to about 7 miles first.
async function loadWeather(lat: number, lon: number) {
  const key = `${lat},${lon}`;
  if (weather.key === key && Date.now() - weather.at < WEATHER_EVERY) return;
  if (stations.key !== key) {
    const place = await getJson(`https://api.weather.gov/points/${key}`);
    const url = place?.properties?.observationStations;
    const list = url ? await getJson(url) : null;
    stations = { key: list ? key : '', ids: (list?.features || []).slice(0, 4).map((f: any) => f.id) };
  }
  let text: string | null = null;
  for (const id of stations.ids) {
    const p = (await getJson(`${id}/observations/latest`))?.properties;
    if (p?.textDescription && Date.now() - Date.parse(p.timestamp) < OBSERVATION_MAX_AGE) {
      text = p.textDescription;
      break;
    }
  }
  weather = { text, at: Date.now(), key };
}

async function where(): Promise<{ lat: number; lon: number } | null> {
  try {
    // Only uses a permission the person already gave. It never asks.
    const { granted } = await Location.getForegroundPermissionsAsync();
    if (!granted) return null;
    const p =
      (await Location.getLastKnownPositionAsync({ maxAge: 6 * 60 * 60 * 1000 })) ||
      (await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.Low }));
    return p ? { lat: Math.round(p.coords.latitude * 10) / 10, lon: Math.round(p.coords.longitude * 10) / 10 } : null;
  } catch {
    return null;
  }
}

function set(scene: SkyScene, south: boolean) {
  const phase = moonPhase(new Date());
  if (scene === sky.scene && south === sky.south && Math.abs(phase - sky.phase) < 0.01) return;
  sky = { scene, phase, south };
  listeners.forEach((f) => f(sky));
}

export function refreshSky(): Promise<void> {
  running ||= (async () => {
    const at = await where();
    if (!at) return set(pickByClock(new Date()), false);
    const known = weather.key === `${at.lat},${at.lon}` ? weather.text : null;
    set(pickScene(known, at.lat, at.lon, new Date()), at.lat < 0);
    await loadWeather(at.lat, at.lon);
    set(pickScene(weather.text, at.lat, at.lon, new Date()), at.lat < 0);
  })()
    .catch(() => {})
    .finally(() => {
      running = null;
    });
  return running;
}

/** One shared sky for the whole app, however many screens show it. */
export function useSky(): Sky {
  const [value, setValue] = useState(sky);
  useEffect(() => {
    listeners.add(setValue);
    setValue(sky);
    refreshSky();
    timer ||= setInterval(() => AppState.currentState === 'active' && refreshSky(), CHECK_EVERY);
    const sub = AppState.addEventListener('change', (s) => s === 'active' && refreshSky());
    return () => {
      listeners.delete(setValue);
      sub.remove();
      if (!listeners.size && timer) {
        clearInterval(timer);
        timer = null;
      }
    };
  }, []);
  return value;
}
