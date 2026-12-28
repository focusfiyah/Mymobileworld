# Thirrsty live background (next app update, 1.0.18)
Status: 2026-12-28 preview + plan sent to Ralph, waiting on his review. No app code touched. Cost $0.
Page: https://claude.ai/artifact/V3TqgEUPnYS7zdoAXVL7ax (slug e317e909-0ca4-475f-a209-8b1c43e0b741)

Ralph's ask: video-real backgrounds that follow each person's location: time of day, weather, moon; include Cody's timeline fix.
- 13 loops in scenes.json; `pull.py IDS` downloads, `loop.py NAME` builds (skyline locked, 1 s fade), 720p copies go in the app (15 MB for all).
- `weather_now.py` = the picking rule (NWS + sun and moon position). Port this logic to the app.
- `phases.py`: moon-free night loop + one see-through moon per phase (Ralph 2026-12-28: show new, half, full, all phases). New moon = no moon.
- `video.py` preview video, `build_page.py` page, `check.py loops|seams|picker|page|video`.
- App: expo-video ~58.0.13 and expo-location ~58.0.20 already installed. Start from the newest code (Cody's commit, home.tsx + PostCard.tsx), next version 1.0.18; build numbers need an App Store Connect sign-in.
- Replaces NightCity in AmbientBackground / AuthBackground / LuxuryIntro.
