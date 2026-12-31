// Which sky to show for a place, a moment and the weather there. Pure functions, no React Native imports.
export type SkyScene =
  | 'sunny' | 'cloudy' | 'afternoon' | 'sunset' | 'moon' | 'night' | 'cloudynight'
  | 'rainday' | 'rainnight' | 'storm' | 'snowday' | 'snownight' | 'fog';

const R = Math.PI / 180;
const J2000 = Date.UTC(2000, 0, 1, 12);
const days = (t: Date) => (t.getTime() - J2000) / 86400000;
const altitude = (lat: number, lon: number, d: number, ra: number, dec: number) => {
  const h = (280.46061837 + 360.98564736629 * d + lon) * R - ra;
  const p = lat * R;
  return Math.asin(Math.sin(p) * Math.sin(dec) + Math.cos(p) * Math.cos(dec) * Math.cos(h)) / R;
};
const TILT = 23.439 * R;

export function sunElevation(lat: number, lon: number, t: Date): number {
  const d = days(t);
  const a = (357.528 + 0.9856003 * d) * R;
  const l = (280.46 + 0.9856474 * d + 1.915 * Math.sin(a) + 0.02 * Math.sin(2 * a)) * R;
  return altitude(lat, lon, d, Math.atan2(Math.cos(TILT) * Math.sin(l), Math.cos(l)), Math.asin(Math.sin(TILT) * Math.sin(l)));
}

function moonLongitude(d: number) {
  return (218.316 + 13.176396 * d + 6.289 * Math.sin((134.963 + 13.064993 * d) * R)) * R;
}

/** 0 = new moon, 0.25 = first half, 0.5 = full, 0.75 = last half. */
export function moonPhase(t: Date): number {
  const d = days(t);
  const x = (moonLongitude(d) / R - (280.46 + 0.9856474 * d + 1.915 * Math.sin((357.528 + 0.9856003 * d) * R))) / 360;
  return x - Math.floor(x);
}

/** The moon is above the horizon and lit enough to see. */
export function moonIsUp(lat: number, lon: number, t: Date): boolean {
  const d = days(t);
  const l = moonLongitude(d);
  const b = 5.128 * R * Math.sin((93.272 + 13.22935 * d) * R);
  const ra = Math.atan2(Math.sin(l) * Math.cos(TILT) - Math.tan(b) * Math.sin(TILT), Math.cos(l));
  const dec = Math.asin(Math.sin(b) * Math.cos(TILT) + Math.cos(b) * Math.sin(TILT) * Math.sin(l));
  return altitude(lat, lon, d, ra, dec) > 5 && (1 - Math.cos(2 * Math.PI * moonPhase(t))) / 2 > 0.02;
}

/** weather = the National Weather Service text ("Light Rain", "Mostly Clear"...), or null when unknown. */
export function pickScene(weather: string | null, lat: number, lon: number, t: Date): SkyScene {
  const now = sunElevation(lat, lon, t);
  const falling = sunElevation(lat, lon, new Date(t.getTime() + 600000)) < now;
  const w = (weather || '').toLowerCase();
  const dark = now < -4;
  if (w.includes('thunder')) return dark ? 'storm' : 'rainday';
  if (/snow|flurr|sleet|ice|wintry|blizzard/.test(w)) return dark ? 'snownight' : 'snowday';
  if (/rain|shower|drizzle/.test(w)) return dark ? 'rainnight' : 'rainday';
  if (/fog|mist|haze|smoke/.test(w)) return dark ? 'cloudynight' : 'fog';
  if (/overcast|mostly cloudy|^cloudy/.test(w)) return dark ? 'cloudynight' : 'cloudy';
  if (dark) return moonIsUp(lat, lon, t) ? 'moon' : 'night';
  if (now < 6) return 'sunset';
  return falling && now < 18 ? 'afternoon' : 'sunny';
}

/** No location: go by the phone's own clock. */
export function pickByClock(t: Date): SkyScene {
  const h = t.getHours() + t.getMinutes() / 60;
  if (h >= 6.5 && h < 15) return 'sunny';
  if (h >= 15 && h < 17) return 'afternoon';
  if (h >= 17 && h < 19) return 'sunset';
  return 'night';
}
