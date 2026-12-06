# PocketCode mobile task-intake preview

A dependency-free, static, phone-first draft workspace. It demonstrates explicit source entry and a metadata-only inventory for files selected by the user, while keeping the execution boundary honest.

## Included

- Editable Python source (type or paste only; maximum 65,536 UTF-16 code units, matching the browser textarea limit; some emoji count as two code units). The prefilled example is starter text only, not executed or connected to selected files.
- Explicit multi-file selection for filenames ending in `.txt` or `.csv`; only the filename extension is checked. Selected files enter a metadata-only inventory and are not attached to the source or available to Python.
- Visible limits: 256 KiB per file, five inventory entries maximum, 1 MiB combined inventory size. Existing entries and new selections count together.
- Narrow layouts wrap the header and file controls, allow the native picker to shrink, stack file rows and lower panels, and wrap long filenames without relying on horizontal page scrolling.
- Filename and exact byte-size inventory; each value is labelled `Size:` and displayed as an unrounded byte count (for example, `Size: 1,024 bytes`). Filenames are inserted as text, not markup. Invisible control and bidirectional-formatting code points are shown as `\\u{...}` escapes; valid Unicode text is preserved without normalization. Names wrap rather than being ellipsized, and their direction is isolated from adjacent size metadata. Extension validation uses the original browser filename; chooser `accept` is convenience, not validation. `.txt`/`.csv` filename extensions are checked after selection; MIME labels and file contents are not inspected.
- Clear-selection action returns keyboard focus to the file picker before disabling the now-empty Clear button; visible validation/rejection feedback; cancelling the chooser resets its value, leaves the existing inventory unchanged and reports cancellation; the selected-file inventory is a named list whose empty placeholder and populated rows are each exposed as list items; concise polite status messages announce selection, cancellation, rejection and clearing once, avoiding a second full-list announcement.
- Source typing updates its UTF-16 code-unit count without announcing every keystroke; chooser outcomes use one dedicated polite, atomic task-status region, while copy outcomes use a separate polite, atomic copy-status region. The named inventory list is not a live region, avoiding duplicate announcements when its contents change. Accepted-selection feedback follows the inventory update and list render; rejection, empty-selection and cancellation feedback report the unchanged count without mutating or rerendering the list. Announcements do not script focus movement; Clear retains its explicit focus return to the picker.
- Rejected batches are atomic: no entries from the incoming selection are added, the prior inventory stays intact, the picker resets, and status reports zero additions plus the unchanged inventory count. Rejection precedence is deterministic: combined entry count, incoming filename extensions, incoming per-file size, then aggregate size across the combined inventory. Each message names its actual bound; the aggregate message refers to the combined inventory, including prior entries. Accepted status distinguishes the number added in this batch from the resulting combined-inventory count; both use grammatical singular/plural wording. Empty change events return before inventory mutation or rerender, reset the chooser, and report zero additions plus the unchanged current count. Clear reports that zero entries remain. Accepted status also states that the inventory is metadata-only and file contents were not read or uploaded. Zero-byte `.txt`/`.csv` files are valid metadata entries; only values above the per-file or aggregate upper bounds are rejected. Exact upper size limits are inclusive.
- Run is permanently disabled and labelled unavailable.
- Selectable/copyable generic illustrative handoff; it contains no source or selected-file details from the current draft and asks what a future real execution report should include.

## Deliberate boundaries

This preview does not execute Python, attach selected files to source, make selected files available to Python, inspect file contents, upload files, make network requests, persist drafts, create job or execution IDs, produce output artifacts, or claim a real run. Draft source and selected-file metadata exist only in the current page session. Reloading discards them.

The file chooser is an explicit user action. There is no clipboard polling, drag/drop capture, background file access, or automatic import. The file list displays metadata only; it does not read file bytes.

No runtime, provider, framework, API, storage engine, host, or execution transport is selected. No deployment or Actions run is part of this slice.

## Session lifecycle

The source editor starts with editable example text. Typing, pasting or deleting text changes only the in-page draft and its code-unit counter; it does not submit the task or change inventory status. The counter is initialized on page load and updated on source input. There is no source-reset control: select and delete text in the editor to clear it.

The file inventory starts empty. Accepted selections append distinct entries, including re-selections, then reset the chooser; status separately reports the batch delta and resulting combined-inventory count with correct singular/plural wording, and reiterates that contents were not read or uploaded. An empty change event returns before inventory mutation or rerender, resets the chooser, and reports zero additions plus the unchanged current count. Rejected batches add zero incoming entries, reset the chooser and preserve prior entries; rejection feedback includes the retained inventory count. Cancellation resets the chooser before reporting without changing inventory and includes its current count. Clear empties the inventory, resets the chooser, returns focus to the still-enabled picker before rerendering disables Clear, then announces that zero entries remain. Accepted, rejected, empty and cancelled chooser outcomes do not script focus changes; native chooser focus return needs browser/device validation.

Source and inventory metadata exist only in page memory; the on-page file-picker explanation states this explicitly. Reloading or leaving discards them; nothing is restored. The example handoff is fixed and generic, not a snapshot of either state.

## Preview

Open `index.html` directly in a modern browser. No external assets or dependencies are required.

## Static checks

From the repository root:

```sh
python scripts/check_mobile_prototype.py
python -m unittest scripts.test_check_mobile_prototype -v
```

The regression suite reads the actual `prototypes/mobile-runner/index.html` as its fixture and mutates source snippets to test checker failures. Checks inspect HTML/source text only; they do not parse the DOM, execute JavaScript, validate browser behavior, prove accessibility with assistive technology, or execute submitted Python. The checker is a regression guard, not a security boundary. iOS/Android and screen-reader validation remain **NOT RUN**.
