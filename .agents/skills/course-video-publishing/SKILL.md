---
name: course-video-publishing
description: Publish a recorded class of the Platform Engineering with Kubernetes course to the course video channel — transcribe the recording, build chapters, write the title and description, generate the thumbnail, add it to the course playlist and set visibility. Also use it to run a consistency pass over already published videos.
metadata:
  short-description: Publish and normalise course class videos
---

# Publishing course class videos

This skill covers one recorded class, from the local file to a published video: transcription, chapters, title, description, thumbnail, playlist and visibility. It also covers the periodic consistency pass over the whole channel.

The visual design of the thumbnail lives in the [thumbnail skill](../youtube-course-thumbnails/SKILL.md). Read it before generating images; this skill only handles rendering and publishing.

## Hard rule: unlisted, always

Course videos are **Unlisted**. Never set one to Public, never use the "Publish" shortcut that makes a video public, and never run a bulk edit that changes visibility. If a dialog offers to publish, read what it is about to do before accepting it.

Before closing the task, confirm the visibility on every video touched. When in doubt, leave it private rather than public: a private video can be fixed later; a public one has already been indexed.

## Ground rules

- Never commit channel IDs, playlist IDs, account names, API keys or screenshots of the studio into the repository. Take those from the current session and keep them out of the tree.
- Do not invent chapter timestamps. Every time comes from the transcript or from watching the recording.
- Do not rewrite the substance of a class when normalising. Fix the footer, the branding and the date format; leave the author's prose about the class alone.
- One class, one pass. Finish transcription, then chapters, then metadata, then the thumbnail, then publish; do not interleave.
- Verify against the public surface, not against the editor. A saved form proves nothing; the watch page and the playlist do.

## 1. Recordings and transcriptions

Recordings live outside the repository, one file per class, named `YYYY-MM-DD - Tema.mp4`. Keep the transcript beside the video with the same prefix:

```text
2026-12-15 - Taints, tolerations, Kustomize, Helm y operadores.mp4
2026-12-15 - transcripcion.srt
2026-12-15 - transcripcion.txt
```

Transcribe with whisper.cpp, Spanish, timestamps included:

```bash
ffmpeg -i "2026-12-15 - Tema.mp4" -ac 1 -ar 16000 -vn /tmp/2026-12-15.wav
whisper-cli -m "$HOME/models/ggml-large-v3-turbo.bin" -l es \
  -f /tmp/2026-12-15.wav -osrt -otxt -of /tmp/2026-12-15
```

A three hour class takes roughly twenty minutes. Run it in the background and do something else; both outputs are written when it finishes. Copy the `.srt` and `.txt` next to the video once the last cue matches the farewell, which is the sign that the run reached the end.

The transcript is machine output: expect misheard names and split words. Use it for structure and timing, never as quotable text.

## 2. Chapters

Rules that YouTube enforces and that are easy to break:

- The first chapter is exactly `00:00:00`.
- At least three chapters, each at least ten seconds long.
- Ascending times, one chapter per line, `HH:MM:SS Título`, plain text.
- The block goes under a line that reads `Capítulos:` at the end of the description.
- Videos over an hour use `HH:MM:SS`, never `MM:SS`: `01:12` would mean one minute twelve seconds.

Derive the structure from the transcript rather than from memory. Sampling the text every three minutes gives the skeleton, and searching for the exact moment a topic starts fixes the boundary:

```python
# first cue after a given second that contains a phrase
[(t, s) for t, s in cues if t >= start and phrase.lower() in s.lower()][0]
```

Keep the probe phrases literal but resilient: speech recognition mangles product names, so look for the sentence around the concept, not for the brand. When two probes disagree, trust the sampled three minute windows over a single keyword hit.

Aim for twelve to eighteen chapters in a three hour class. Chapter titles describe what happens in the class, not the tool: `Laboratorio: taints, tolerations y node selectors` reads better than `kubectl taint`.

## 3. Title

```text
YYYY/MM/DD - Tema de la clase
```

Year first: it sorts correctly in the channel listing and in the playlist. The theme is short, in Spanish, and names what the class actually did, including the platform when it matters for the students (`... sobre AWS con kOps`).

## 4. Description

Two or three paragraphs about the class, then the footer, then the chapters. The canonical tail is:

```text
Material: https://github.com/raelga/kubernetes-talks
Platform Engineering with Kubernetes · 2026–2027
```

Optionally, before the footer, one line pointing at the next class:

```text
La próxima sesión: <tema>.
```

No institution names, no course-marketing lines, no emoji. The footer is identical in every video, which is what makes the channel look maintained.

## 5. Thumbnail

Follow the thumbnail skill for design, then render with the bundled script:

```bash
python3 scripts/thumbnail.py 12 13        # writes /tmp/thumb-sessionNN.png
```

The script holds the measured template geometry, the palette sampled from the reference images and one `SPECS` entry per session: accent colour for the right panel, top label, kicker, two headline lines, subtitle, meta line and the illustration function. Add a spec for the new session instead of editing the shared frame.

Check the result at 760 px wide before publishing: headline legible, nothing clipped, accented panel label fitting inside its width. Copy the final file to `2026/assets/thumbnails/youtube-sessionNN-thumbnail.png` and commit it with the class.

## 6. Publishing in the studio

Open the studio in the relay browser and work through the upload editor. The details that cost time:

- **Save can be off-screen.** The editor header is wider than a narrow window; `Save` sits beyond the viewport. Click it through the DOM (`Array.from(document.querySelectorAll('ytcp-button')).find(b => b.innerText.trim() === 'Save').click()`), never by coordinates. Coordinate clicks silently do nothing and the form is discarded.
- **`Cmd+A` does not select inside the title field.** Focus it and select with a DOM range: `range.selectNodeContents(el); selection.addRange(range)`. Typing after a click inserts into the middle of the text.
- **`#description-textarea` is a wrapper.** It contains the label and the help text; the editable is `#description-textarea [contenteditable="true"]`. Read and verify that element, not the wrapper.
- **Dropdowns need a real click.** The playlist selector and the visibility radios ignore synthetic `.click()` on the wrapper; click their coordinates, or the `tp-yt-paper-radio-button` element itself for radios.
- **Visibility is a separate step.** `Details → Video elements → Initial check → Visibility`, then choose `Unlisted` and save. Selecting `Public` by mistake is the single worst error possible here: the three radios sit next to each other and the click lands where the layout was a moment ago.
- **Audience is mandatory.** Pick `No, it's not made for kids` before leaving Details.
- **Checks may still be running.** Publishing during the initial check raises a confirmation dialog. Either wait for the checks or accept it deliberately; do not let the dialog sit unanswered.

## 7. Verification

Do not trust the editor. Check:

0. Visibility reads `Unlisted` in the studio listing for every video touched, and the watch page does not offer the usual public affordances.
1. The watch page: title, description and, moving the progress bar, that the chapter name appears in the player. That proves YouTube parsed the timestamps.
2. The public playlist: expected number of videos, chronological order, all visible.
3. The thumbnail in the studio listing, and if in doubt the public image CDN.

Playlist order is manual. A video added later than a newer one lands at the end out of order; remove it from the playlist and add it again so it appends in date order.

## 8. Consistency pass

When several classes have accumulated, normalise the channel in one sweep. For each video read the title and description, compute the corrected pair, write it, save, and verify by reopening.

Normalisation rules:

1. Rewrite `DD/MM/YYYY - Tema` to `YYYY/MM/DD - Tema`.
2. Drop every line containing the institution name, in any of its variants.
3. Cut the body at `Material:` and at `Capítulos:`; keep the body, keep the chapters verbatim.
4. Rebuild the tail with the canonical two lines.
5. Collapse runs of blank lines and trim.
6. Leave visibility untouched; if a video is not Unlisted, stop and fix that first.

Two pitfalls: synthetic keystrokes DO update the model, so a correct-looking form with a disabled `Save` means the click never landed; and a description can look right in the panel while the wrapper text still holds the old copy, so compare against the `[contenteditable="true"]` element.
