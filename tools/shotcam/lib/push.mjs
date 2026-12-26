// Sends one alert to one phone. The key pair lives in the private store ("vapid", made once by `store.py alertkey`).
import * as webpush from 'web-push';
export const newKeys = () => webpush.generateVAPIDKeys();
export const pusher = keys => async (sub, payload) => {
  try { return (await webpush.sendNotification(sub, JSON.stringify(payload), {TTL: 172800, urgency: 'high', timeout: 8000, vapidDetails: {subject: 'https://shotcam-azariah.netlify.app', ...keys}})).statusCode; }
  catch (e) { return e.statusCode || 0; }
};
