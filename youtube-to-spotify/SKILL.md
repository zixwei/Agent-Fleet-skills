---
name: youtube-to-spotify
description: "Add songs from YouTube Mix/video links (or a pasted song list) to a Spotify playlist through the Spotify web player, skipping duplicates and picking original versions."
---

# YouTube → Spotify playlist

Use when the user sends YouTube links (Mixes, artist Mixes, single videos) or a list of song names and wants those songs in a Spotify playlist. Works for any Spotify user, including Android users who don't use Apple Music.

## Where to work
- Use the built-in browser (preferred) or Claude in Chrome. Keep one tab on the Spotify web player (`https://open.spotify.com`) and one tab for reading YouTube.
- Everything happens through Spotify's normal interface (its search box and **Add** buttons). Don't try to read or reuse the web player's access token or call Spotify's API with it.

## 1. Get the destination
- If the user hasn't named a playlist the first time, ask once (existing playlist / new playlist + name). After that, keep adding to the same playlist unless they say otherwise.
- If a new batch has a clearly different vibe, a one-line check is fine; otherwise just proceed.

## 2. Read the YouTube track list
**YouTube Mix (list=RD<videoId>):** open `https://www.youtube.com/watch?v=<videoId>&list=<listId>` (the video id is the list id minus the leading `RD`). The `/playlist?list=RD...` page shows nothing.
**YouTube artist Mix (list=RDEM...):** open `https://www.youtube.com/watch?list=<listId>` with no `v`.
Then run JS (wait ~4s first):
```js
[...document.querySelectorAll('ytd-playlist-panel-video-renderer')].map((i,n)=>(n+1)+'. '+i.querySelector('#video-title')?.innerText?.trim()+' || '+i.querySelector('#byline')?.innerText?.trim())
```
**Single YouTube video:** read the page title.

If YouTube shows a Google "sorry" / not-a-robot page (HTTP 429), never solve it. Ask the user to open the browser pane (Cmd/Ctrl+Shift+B in the Claude desktop app), tick the box, and say "done", or paste the song names.

## 3. Clean the list
- Turn video titles into `Song – Artist (film)`; drop words like Lyrical, Full Video, Official Video, 8K, actor names.
- Remove repeats inside the source (Mixes often repeat a song).
- Remember songs that were not on Spotify in earlier batches, so you don't search for them again.

## 4. Check Spotify sign-in
On `https://open.spotify.com` run:
```js
({signedIn: !!document.querySelector('[data-testid="user-widget-link"]'), loginButton: !!document.querySelector('[data-testid="login-button"]')})
```
If not signed in, ask the user to click **Log in** and enter their password and code themselves. Never type credentials.

## 5. Open (or create) the playlist
- **Existing playlist:** open it from the library or its `https://open.spotify.com/playlist/<id>` link.
- **New playlist:** click **Create** → **Playlist** (it opens as "My Playlist #N"). Click the title (the "Edit details" button), select the name field, type the name, click **Save**.
- The playlist page has a search box, placeholder **"Search for songs or episodes"**, under "Let's find something for your playlist". If you can't see it, scroll to the bottom of the playlist and click **Find more**.

## 6. What's already in the playlist
- Public playlists: open `https://open.spotify.com/embed/playlist/<id>` and use get_page_text. It lists every track with artists, with no scrolling.
- Otherwise read the rows on the playlist page (`[data-testid="playlist-tracklist"] [data-testid="tracklist-row"]`), scrolling for long playlists.
- Compare by normalized title (lowercase, drop `(...)`/`[...]` parts and punctuation) plus artist, and set aside songs that are already there. Do this every time: Spotify adds duplicates silently (step 7).

## 7. Search and add (run in the playlist tab)
The search box is a React input, so set it like this and read the results:
```js
const inp = document.querySelector('input[placeholder="Search for songs or episodes"]');
const setVal = (el, v) => { const s = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; s.call(el, v); el.dispatchEvent(new Event('input', {bubbles:true})); };
const results = () => [...document.querySelectorAll('button[aria-label="Add to Playlist"]')].map((b,i)=>({i, row: (b.closest('[role="row"]')||b.parentElement.parentElement.parentElement).innerText.split('\n').filter(Boolean).filter(t=>t!=='Add').slice(0,2).join(' | ')}));
```
1. **Search pass:** for every song, `setVal(inp, '<song> <artist>')`, wait ~2.5s, save `results().slice(0,5)`. Do the whole batch in one script and print it.
2. **Pick** the right result index for each song (rules below).
3. **Add pass:** for each pick, search again, wait ~2.5s, then click `document.querySelectorAll('button[aria-label="Add to Playlist"]')[index]`, and wait ~1.5s before the next one. Log the row text you clicked.
4. Spotify does **not** warn about duplicates here. It adds the same song again without asking, so step 6's check must run first. If a duplicate slips in, open that row's `[data-testid="more-button"]` and choose **Remove from this playlist**.
5. Clear the search box (`setVal(inp, '')`) when done.

## 8. Pick the right version
- Prefer the original film soundtrack or the original single. Titles like `Song (From "Film")` are fine.
- Avoid remix, lofi, slowed/reverb, sped up, vocals only, instrumental, karaoke, DJ mix, unplugged (unless the source is that version), and covers/remakes by other artists.
- Check the artist matches. Many unrelated songs share a title.
- If none of the top 5 fits, try one more search with the film or album name. Still nothing: skip it and list it as not found.

## 9. Verify
Re-read the playlist (step 6) and confirm every picked song is there and the count went up by exactly the number added.

## 10. Report (short; match the user's language, e.g. Hinglish)
- How many added and the new total, with the added songs listed (or the highlights for big batches).
- How many were skipped because they were already in the playlist.
- Which songs weren't found on Spotify, with any alternative versions you saw; offer to add one.
- No recap of the steps.
