# Unit 224 — mobile-preview HTML media-element playback audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `9f2859379cd8495790f6b228c87c88487d5d2906`  
**Scope:** direct HTML `<audio>` / `<video>` media-element creation and playback initiation, including `HTMLMediaElement.play()` and declarative/scripted autoplay. Static source/test review and public-standard research only; no media resource was loaded, playback initiated, output device used, or sound/video presented.

## Scope separation

U223 explicitly excluded HTML `<audio>` / `<video>` playback and Media Session. This unit covers the distinct HTML media-element playback surface, not Web Audio graph synthesis/output (U223), microphone/camera/screen capture or media-device enumeration (U212), or network/resource loading.

In scope:
- static `<audio>` and `<video>` elements, including `autoplay` markup and `autoplay` property;
- direct `new Audio(...)`, `document.createElement("audio"|"video")`, and media-element acquisition followed by `play()`;
- direct `HTMLMediaElement.play()` / `pause()` calls and direct playback-state observation relevant to initiation;
- direct autoplay/loop/muted controls where they determine whether a media element starts or continues playback.

Out of scope: media `src` / `source` assignment and resource loading, `load()`, `srcObject`, MediaStream/MediaSource, `captureStream()`, MediaRecorder, Media Session, Picture-in-Picture, `setSinkId()` / output-device selection, encrypted-media/DRM, Web Audio/AudioWorklet, WebRTC, media track capture, aliases/computed/indirect invocation, native APIs, browser autoplay configuration, and deployed response-header/iframe policy. Resource-loading and media-capture boundaries have separate prior audits; this unit does not re-audit them.

## Exact repository source pins

The active branch ref resolves to reviewed HEAD `9f2859379cd8495790f6b228c87c88487d5d2906`. Its latest five commits are:
1. `9f2859379cd8495790f6b228c87c88487d5d2906` — reconcile U223 coverage counts (STATE);
2. `c342bc1a2487abe910dea84b76a12aea7ff9f44a` — reconcile U223 coverage counts (NEXT_TASK);
3. `d18c0e4aad4fb48067ebc5f819ee92723384939c` — index U223 Web Audio audit;
4. `c68c5b1c16f9e09fc74c0ed9a0a74dc158e218fc` — checkpoint U223;
5. `5bb6dddb17fa4a06b6d9514cd2ca8f4509deffe9` — record U223 findings (STATE).

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; `FORBIDDEN_SCRIPT` and markup/script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines / 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line current intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

The four source blobs match the pinned U223 audit. The active branch is exactly at the reviewed HEAD; it is seven commits ahead of the U223 audit commit and zero behind. The seven intervening commits are continuity/documentation changes, not checker, test, preview or SECURITY changes.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple contains no `HTMLMediaElement`, `HTMLAudioElement`, `HTMLVideoElement`, `play()`, `autoplay`, `pause()`, or media-element predicate.
2. The checker extracts inline `<script>` blocks and scans those blocks against `FORBIDDEN_SCRIPT`. Its markup-level external-resource predicate covers `<link>`, `<img>` and `<iframe>` with `src`/`href`; it does not name `<audio>` or `<video>`, nor does it inspect media autoplay attributes. Thus a media element can be outside both the direct script API list and the explicit static-resource element list.
3. A full-file scan of the 1,431-line focused test module found no `HTMLMediaElement`, `HTMLAudioElement`, `HTMLVideoElement`, `<audio>`, `<video>`, `autoplay`, `playsinline`, or direct `.play()` / `.pause()` fixture. The 252-method count is static inspection, not test execution.
4. The 224-line preview contains no audio/video element, media playback API or autoplay attribute. It does contain a CSS custom property/class named `--muted` / `.muted`; this is presentation styling, not the media-element `muted` property.
5. `SECURITY.md` contains no explicit HTML media-element playback/autoplay policy.
6. U223's source-pinned report expressly excludes HTML media-element playback; this is an adjacent, distinct boundary rather than a repeat of its Web Audio graph audit.

## Finding — direct HTML media playback is outside explicit checker coverage

**VERIFIED:** no dedicated media-element playback/autoplay predicate or focused fixture exists in the pinned checker/tests; the current preview contains no media playback; and the security checklist has no explicit media-element policy. The checker does not currently reject `<audio autoplay>` / `<video autoplay>` through its named external-resource element predicate.

**INFERRED:** direct inline-script use of `new Audio()`, `createElement("audio"|"video")`, or media-element `play()`, and static audio/video markup with autoplay, is not rejected by a media-element-specific checker rule. This is a static coverage finding, not proof that a browser will allow playback, that any media source is reachable, or that an output device is available.

The WHATWG HTML Living Standard defines `audio` and `video` as media elements sharing `HTMLMediaElement`. The `play()` algorithm attempts playback and returns a promise; if the element is not allowed to play, it rejects with `NotAllowedError`. The standard's autoplay eligibility also depends on the document's autoplay Permissions Policy and browser/system permission. MDN explains that browser autoplay restrictions apply both to declarative autoplay attributes and script-initiated `play()`; muted video or video without an audio track can be treated differently by autoplay blocking. The `autoplay` Permissions Policy directive has a default allowlist of `self`, but browser policy and user preferences remain additional controls. These platform controls are not a PocketCode source-checker rule and do not prove the policy of a deployed preview.

Media-element playback can produce audible or visual output and consume device, network and decoding resources. This audit deliberately does not attribute the network request or resource-loading surface to this finding: source URL assignment, source selection, `load()` and media fetching are outside this unit and must be assessed under the resource-loading boundary.

## M224-01 — bounded regression proposal (owner-gated)

If Slice 1 must explicitly exclude media playback/output, consider inert source-only mutation fixtures for:
- static `<audio>` and `<video>` markup with `autoplay`;
- direct `new Audio()` and `document.createElement("audio"|"video")`;
- direct `play()` on a known media-element reference and direct autoplay-property enablement;
- representative direct pause/loop/muted state changes only if the intended policy is to prohibit media elements entirely rather than only automatic playback.

Use API-specific patterns and positive controls for prose mentioning audio/video, CSS class names such as `.muted`, ordinary buttons and the existing copy/paste flow. Do not broaden the rule to generic `play`, `video`, `audio`, or `muted` text. Keep source loading, `srcObject`, capture, Media Session, Picture-in-Picture, output routing and indirect invocation as separately scoped surfaces.

**Owner gate:** M224-01 is a proposal only. It does not authorize checker/test edits, adding media elements, loading media sources, invoking playback, sound/video output, capture/recording, browser/device validation, Permissions Policy or deployment changes, runtime/provider/host/storage/transport/origin selection, or spend.

## Evidence and limits

- **VERIFIED:** active branch HEAD and latest five; exact source blob pins; checker pattern and markup-scan behavior; no scoped test fixture or current-preview use; U223 explicit exclusion.
- **INFERRED:** direct scoped media-element playback is outside media-specific checker coverage.
- **UNKNOWN:** browser autoplay policy, applied Permissions Policy and iframe allowances, user activation, available codecs, source reachability, device output behavior and deployed origin configuration.
- **NOT RUN:** checker, Python tests, CI, browser, media element creation, resource loading, `play()`, audio/video output, media capture, or device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M224-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 224 result:** HTML media-element playback/autoplay is a distinct, currently unused output surface with no explicit checker/test guard. Next: U225 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.

## Public technical references

- WHATWG, [HTML Living Standard — Media elements](https://html.spec.whatwg.org/multipage/media.html) (media-element model, autoplay eligibility, playback algorithm and `NotAllowedError`; accessed 2026-12-10).
- MDN, [HTMLMediaElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement) and [play()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play) (shared audio/video interface, playback promise and rejection behavior; accessed 2026-12-10).
- MDN, [Autoplay guide for media and Web Audio APIs](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay) (script/declarative autoplay and Permissions Policy; accessed 2026-12-10).
