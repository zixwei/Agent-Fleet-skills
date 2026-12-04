---
name: "apple-music-playlist-import"
description: "Add songs from YouTube Mix/video links, Spotify playlists or Apple Music radio stations to an Apple Music playlist via the web player, skipping duplicates and picking original versions."
---

# Apple Music playlist import

Use when the user sends YouTube links (Mixes, artist Mixes, single videos), a Spotify playlist or an Apple Music radio station, and wants those songs in an Apple Music playlist.

## Where to work
- Use the built-in browser (preferred) for everything. The macOS Music app may be blocked for computer use; Apple Music on the web (music.apple.com) works instead.
- Keep one tab on Apple Music (for the API calls) and one tab for reading the source (YouTube / Spotify).

## Privacy note: tell the user once
Before the first API call in a conversation, say in one line that this skill reuses the Apple Music website's own login session (its developer token and the user's Music User Token) inside music.apple.com to search and add songs. The tokens are sent only to Apple and never printed or saved. If the user would rather not, add songs through the website's normal **Add to Playlist** buttons instead. Never print, log, copy or send the tokens anywhere else. Details: the repo's PRIVACY.md.

## 1. Get the destination
- If the user hasn't named a playlist the first time, ask once (existing playlist / new playlist + name). After that, keep adding to the same playlist unless they say otherwise.
- If a new batch has a clearly different vibe (e.g. party songs into a romantic playlist), a one-line check is fine; otherwise just proceed.

## 2. Read the source track list
**YouTube Mix (list=RD<videoId>):** open `https://www.youtube.com/watch?v=<videoId>&list=<listId>` (the video id is the list id minus the leading `RD`). The `/playlist?list=RD...` page shows nothing.
**YouTube artist Mix (list=RDEM...):** open `https://www.youtube.com/watch?list=<listId>` with no `v`.
Then run JS (wait ~4s first):
```js
[...document.querySelectorAll('ytd-playlist-panel-video-renderer')].map((i,n)=>(n+1)+'. '+i.querySelector('#video-title')?.innerText?.trim()+' || '+i.querySelector('#byline')?.innerText?.trim())
```
**Single YouTube video:** read the page title.
**Spotify playlist:** open `https://open.spotify.com/embed/playlist/<id>` and use get_page_text — it lists every track with artists. Don't scroll the normal playlist page; it's virtualized and redirects to a sign-up page.
**Apple Music radio station (`music.apple.com/<storefront>/station/<name>/ra.<id>`):** a station has no fixed list; it keeps generating songs. In the Apple Music tab (with step 5's headers), `POST ${API}/v1/me/stations/next-tracks/<stationId>?limit=10` returns the next batch of songs (`limit` max 10). Call it 3 times for about 30 songs and drop repeats by id. These are already catalog song ids, so skip searching (step 6). This does not start playback. Tell the user it's a radio, so you took the next ~30 songs, and offer another batch.

If YouTube shows a Google "sorry" / not-a-robot page (HTTP 429), never solve it. Ask the user to open the browser pane (Cmd/Ctrl+Shift+B in the Claude desktop app), tick the box, and say "done" — or paste the song names.

## 3. Clean the list
- Turn video titles into `Song – Artist (film)`; drop words like Lyrical, Full Video, Official Video, 8K, actor names.
- Remove repeats inside the source (Mixes often repeat a song).
- Compare against the current playlist (step 5) and set aside songs already there.
- Remember songs that were not on Apple Music in earlier batches, so you don't search for them again.

## 4. Check Apple Music sign-in
On music.apple.com run:
```js
const mk = MusicKit.getInstance(); ({authorized: mk.isAuthorized, storefront: mk.storefrontId})
```
If not authorized, ask the user to click **Sign In** and enter their Apple ID password and code themselves. Never type credentials. The UI can still show a Sign In button for a few seconds after login, so trust `isAuthorized`.

## 5. API calls (run in the Apple Music tab)
`mk.api.music()` ignores POST options, so use `fetch` with the page's own tokens:
```js
const mk = MusicKit.getInstance();
const h = {'Authorization':'Bearer '+mk.developerToken, 'Music-User-Token': mk.musicUserToken, 'Content-Type':'application/json'};
const API = 'https://amp-api.music.apple.com';
```
- **Search:** `GET ${API}/v1/catalog/${mk.storefrontId}/search?types=songs&limit=4&term=<encoded>` → `results.songs.data[]` (id, attributes.name, artistName, albumName). Loop over all songs in one script and print `[id] name — artist (album)`.
- **List playlists:** `GET ${API}/v1/me/library/playlists?limit=100`.
- **Read playlist tracks:** `GET ${API}/v1/me/library/playlists/<pid>/tracks?limit=100`, following `next` until it's gone.
- **Already in the playlist?** Each playlist track has `attributes.playParams.catalogId`. A candidate is a duplicate if its catalog id matches one of those, or if its name matches after normalizing both (lowercase, drop `(...)`/`[...]` parts and punctuation).
- **Create playlist with songs:** `POST ${API}/v1/me/library/playlists` body `{attributes:{name, description}, relationships:{tracks:{data:[{id,type:'songs'}]}}}` → 201; the playlist id looks like `p.XXXX`.
- **Add to existing playlist:** `POST ${API}/v1/me/library/playlists/<pid>/tracks` body `{data:[{id,type:'songs'}]}` → 204.

## 6. Pick the right version
- Prefer the original film soundtrack ("Original Motion Picture Soundtrack") or the original single.
- Avoid remix, lofi, slowed/reverb, sped up, vocals only, instrumental, karaoke, DJ mix, unplugged (unless the source is that version), and covers/remakes by other artists.
- If only compilation copies show up, search again with `<song> <film> Original Motion Picture Soundtrack`. If there's still nothing, a compilation copy of the same recording is fine.
- If only alternate versions exist (e.g. just a vocals-only or acoustic version), skip the song and offer those versions in the report.
- Check the artist matches. Many unrelated songs share a title (e.g. "Putt Jatt Da").

## 7. Add and verify
- Add all picked ids in one POST.
- Wait ~5s, re-read the tracks (paginated) and confirm the count went up by exactly the number added and the last N names match.
- Navigate the Apple Music tab to `https://music.apple.com/<storefront>/library/playlist/<pid>` so the user can see it.

## 8. Report (short; match the user's language, e.g. Hinglish)
- How many added and the new total, with the added songs listed (or the highlights for big batches).
- How many were skipped because they were already in the playlist.
- Which songs aren't on Apple Music, with what alternatives exist; offer to add an alternative.
- No recap of the steps.