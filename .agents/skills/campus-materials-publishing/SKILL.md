---
name: campus-materials-publishing
description: Update the My_Tech_Space / UPC School campus materials pages for the Platform Engineering with Kubernetes course so they render well in the campus editor and stay consistent with the edition calendar. Use when asked to edit, normalise, or redesign a Classroom's "Content" tab.
metadata:
  short-description: Maintain the course campus classroom pages
---

# Campus classroom materials

One Classroom per course module plus one for "Información General" and one for "Trabajo Final". Each aula has a **Content** tab edited through a TinyMCE editor in `presentacio/edit/`. This skill covers how to edit those pages safely and how to restyle them so they do not look like a wall of 13 px grey text.

## Hard rules

- **Never commit credentials or session-scoped IDs into the repository.** Activity URL, Classroom IDs, hosts and cookies belong to the current browser session; read them from the tab, keep them in `/tmp`, never in Git.
- **Back up before you overwrite.** Every save replaces the whole page. Dump `document.querySelector('#cabecera').value` per aula into `/tmp/campus-backups/<name>.json` before the first edit of a session.
- **Verify against the rendered page, not the editor.** After each save, open `.../aules/<id>/material/` and read `.blockText.innerText`, then screenshot. A saved form proves nothing about what students see.
- **Castellan o inglés, never both.** Body text, labels and headings in one language. Technical identifiers (`kubectl`, `nodeSelector`, `EndpointSlices`) stay as-is; they are resource names, not prose.
- **Dates and assignments live in `2026/calendario.md`, `2026/curso.json` and `2026/syllabus-detallado.md`.** Do not invent session dates or teacher names; take them from those files and keep the lab video links that already exist.
- Do not delete or rewrite the institution's branding elsewhere in My_Tech_Space. Only the Content tab is in scope.

## Locating the pages

`.../aules/` lists the eight classrooms. IDs vary per edition and are session-scoped: read them from the listing tab each time, do not hard-code them in the repo. "Trabajo Final" is a Classroom too, separate from M6.

Each Classroom:

- `.../aules/<id>/material/` — what students see
- `.../aules/<id>/presentacio/edit/` — the TinyMCE editor; only this URL can change the content

## What the editor accepts and what it drops

TinyMCE keeps inline `style="..."` on `div`, `p`, `ul`, `li`, `span`, `strong`, `a`, `table` and `hr`. It does **not** render your class or structural CSS, and it drops nothing you need if you style inline. Confirmed working: flex-less card layout, coloured badges, borders, backgrounds, `font-size`, `letter-spacing`, `line-height`, `text-transform`.

Campus stylesheet quirks to design around:

- `.blockText` renders at **13 px, weight 400, colour near-grey** and neutralises bare `h3`/`h4`. Never rely on headings for hierarchy; use a styled `div` label instead.
- The campus is effectively **Latin-1**. `·` and accented characters survive; `—`, `→`, `…` and smart quotes render as `?`. Use `·` and hyphens.
- `display:flex` works but the campus theme adds no utility classes; keep layouts simple block/inline-block.
- Links render campus-blue regardless of your `color`, so weight and underline are the only reliable emphasis for anchors.

## Approved design system

Reuse the generator so the look stays identical across the eight aulas: banner, meta row, section labels, session cards, notes lists, footer. Recreate it (do not copy the campus screenshot into the repo):

- **Banner**: dark slate `#0f172a`, radius 8 px, padding 16/18 px; title 19 px bold white; meta 12 px `#cbd5e1` underneath.
- **Intro paragraph**: 13 px, `#374151`, `line-height 1.55`.
- **Section label**: 11 px, bold, `letter-spacing .1em`, `text-transform uppercase`, `color #2563eb`, `border-bottom 2px solid #e5e7eb`.
- **Session card**: white, `border 1px solid #e5e7eb`, `border-left 4px solid #2563eb`, radius 6 px, padding 10/14 px, margin-bottom 10 px. Badge with the date in `#eff6ff` background and `#1d4ed8` text; bold 14 px `#111827` title after it. Body 13 px `#374151`.
- **Labs / Video line**: 12 px, `#6b7280` label, blue bold links.
- **Notes**: `ul` with `padding-left 18px`, 13 px `#374151`, one line each.
- **Footer**: 11 px `#9ca3af` divider linking labs repo and slides.

## Workflow

1. Read `2026/calendario.md` and `2026/syllabus-detallado.md` for session numbers, dates, teachers and labs; cross-check any video IDs already in the aula.
2. Back up the current Content tab per aula into `/tmp/campus-backups/<name>.json`.
3. Generate the eight HTML bodies (intro plus one per module and Trabajo Final) with the design system in one file per aula, e.g. `/tmp/campus-content/build.py`.
4. In the relay browser, open each `presentacio/edit/`, set the editor HTML with `tinymce.activeEditor.setContent(html)` then `ed.save()`, click the `.boto_envia` Save button, and confirm the URL comes back `status=success&msj_status=dadesDesadesCorrectament`.
5. Open `material/` for each aula, read `.blockText.innerText` and screenshot at least one module to confirm the design rendered. TinyMCE silently drops unsupported markup; absence in the render means the editor stripped it.
6. Do not touch Grades, Forum, Participants or the activity header.

The `.boto_envia` click is a synthetic DOM click; it works because the campus listens for it directly, unlike Google Studio dropdowns. If a save ever comes back without `msj_status=dadesDesadesCorrectament`, stop and report rather than retry blindly.
