# AI FDE Roadmap 2027 — v2

134 tasks: 104 core, 26 conditional credential tasks, 4 optional depth tasks. Seven competency gates. Original IDs and browser storage key preserved. Public Claude Academy courses and professional certifications now have separate branches; partner-dependent exams do not block core progress. Dates are targets, not deadlines. Check current exam access, blueprints, fees and policies before booking.

## Windows — recommended, real file autosave
1. Extract the entire ZIP to a permanent folder (do not run from inside the archive).
2. Install Python 3.9+ if needed: https://www.python.org/downloads/windows/ (enable Add Python to PATH if offered).
3. Double-click `START-WINDOWS.bat`. If the browser does not open, visit http://127.0.0.1:8765/.
4. Tick tasks and wait for **Saved to local progress file**. Keep the launcher window running while using the tracker. Close after the save confirmation; reopen with the launcher next time.

The actual progress file is `%USERPROFILE%\.ai-fde-roadmap\progress.json` (macOS/Linux: `~/.ai-fde-roadmap/progress.json`). It is outside the repository and survives upgrading the project or clearing browser data. Use one active tracker tab at a time; latest save wins. Export backups regularly. No network account or API keys required. The server is loopback-only. On macOS/Linux run `python3 serve.py`; on Windows terminal run `py -3 serve.py`. If port 8765 is already in use by this tracker, open the existing URL; otherwise free the port.

## GitHub Pages — browser autosave
1. Export progress from any existing tracker first.
2. Create or open the `ai-fde-roadmap` repository. Upload/replace the source files in its root and commit to `main`.
3. Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/ (root)` → Save.
4. Use the published URL, e.g. https://YOUR-USERNAME.github.io/ai-fde-roadmap/, not the HTML preview on GitHub.
5. Tick items and look for **Saved in this browser**. Return to the same URL in the same non-private browser profile. Pages does not execute Python; `serve.py` is for local use only. Browser data clearing can erase hosted progress; export a backup regularly. Local and hosted progress are not automatically synchronized. Export JSON from one and import into the other. Private repository Pages availability depends on your plan. Never upload personal backup JSON files.

## Upgrading or recovering progress
- Existing v1 task IDs and localStorage key are retained. Progress on the same hosted origin/profile should carry forward.
- If the old tracker still displays ticks, export progress before replacing it. In v2 select Import progress, choose the JSON and confirm.
- If the old tracker lost ticks and there is no backup, re-tick those items; recovery cannot be guaranteed.
- Direct `file:///` mode only has browser storage, which may reset. Use the launcher or Pages instead. Export a backup if using direct file mode.
- Wait for save confirmation before closing. If saving fails, export a backup and restore after resolving the issue.

## Learning workflow
Start with Phase 01 / CS50P. Public Academy is a parallel track, with prerequisite timing. Complete courses only once; related engineering exercises and course completion are separate evidence. Next recommended step follows numbered core phases. Use search and filters; branch checkboxes toggle every item in the branch, including hidden items. Gates require independent demonstration. Conditional certification tasks are excluded from core progress. Ed Donner items are topical, not exact lecture titles. Use current official documentation alongside older videos. Never use employer data, code or credentials.

## Files
- `index.html`: self-contained HTML/CSS/JS tracker.
- `roadmap.json`: curriculum source; to change the website, also update the embedded roadmap data. Preserve IDs.
- `CHECKLIST.md`: nested Markdown checklist; separate from interactive progress.
- `serve.py`, `START-WINDOWS.bat`: local file-backed progress.
- `.gitignore`: excludes conventional backup filenames and Python caches.
