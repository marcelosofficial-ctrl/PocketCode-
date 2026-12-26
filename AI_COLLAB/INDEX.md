# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
Older product and contract rows live in git history. This file tracks the current queue.

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. T8 adds format-1 verdict precedence; golden-byte freeze not performed. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits, latest units

- U273 titlebar-area CSS — `f0309042c062bfab552f883bce9196d51f4287fb`.
- U274 Fenced Frames — `5cec8a5f985d7e573b121ca6380a8875731b9f8b`.
- U275 Topics — `0dad90650c021ee3a2a9d0abadbb9556117c5499`.
- U276 Attribution Reporting — `e163f067e0372d98e1fae9dcecd0910d1c231a89`.
- U277 Popover — `7b8beae14f02d20aaf725fe9a30329246d57a86d`.
- U278 requestIdleCallback — `676cb4b6643bedf5cfc57b9ff9cb77b4a0e35a86`. `setTimeout` still not a ban.
- U279 designMode — `8f234807264ea50707f25f18e5f523fd71fcd35b`. M279-01 gated.
- U280 HTML dialog — `142975f4aaa19d9927c4f665609a67c93fdc75a9`. M280-01 gated.
- U281 window.open — `38558434c311a2cb3c0e16e4b80e61ebb77cc99c`. M281-01 gated.
- U282 createImageBitmap — `a202300b35c122b728c0fffe7c5f1c6a52d8c4b0`. M282-01 gated.
- U283 OffscreenCanvas — `7fbdd00c51e304c104741c184f06a0f947d426e5`. Worker ban is not this coverage. M283-01 gated.
- U284 adoptedStyleSheets — `e08dbfca326e12557472359a24ca863bd78a308b`. M284-01 gated.
- U285 registerProperty — `5710d55cacb6f29ec908b304e284f43cda61fc8c`. M285-01 gated.
- U286 setTimeout — `a9c0f1b84b0989b956e1e7f9f5100569a431cbad`. M286-01 gated.
- U287 startViewTransition — `81ab108a38513eb4a44d36addb4af41cd914fc75`. M287-01 gated.
- U288 requestStorageAccess — `204da628b4d339fbd53975c3f0d4b2a56d137800`. M288-01 gated.
- U289 userAgentData — `646a6dbea6d2a4d892ac6f1247d50a9f2fac7744`. M289-01 gated.
- U290 speculationrules — `b1ea627492689fd6b80a1227d4a91eaa4893556c`. M290-01 gated.
- U291 navigation.navigate — `d15098f1ed37be09a6714fbd31b8900d517e3a91`. M291-01 gated.
- U292 CSS.highlights — `4015c2fb29c7fe3be9a25e67132cb233a2cf5991`. M292-01 gated.
- U294 history.pushState — `cc2e68f25b2b811749fc5b6d972ba07e36c3cd11`. M294-01 gated.
- U295 IntersectionObserver — `2840b6a069eea951aeb6db3eb7e95ed72f36d16b`. M295-01 gated.
- U296 ResizeObserver — `be5bf5cb53d35d78ce1ec3f46691caf3e9760858`. M296-01 gated.
- U297 MutationObserver — `68b01c536b2c03e14a3e0dc752daa1323bde5273`. M297-01 gated.
- U298 BroadcastChannel — `3b5d11b5fe664655ce9ad3efc25919da9424dc04`. M298-01 gated.
- U299 Atomics — `74de9943de43805b1b20b49b4939695d5580376a`. M299-01 gated.
- U300 SharedArrayBuffer — `8b26340c41f3a4708cfc82c0ac8c37e77de42a05`. M300-01 gated.
- U301 MessageChannel — `05571448722a6a0d8616d93c0343866f6aa91282`. M301-01 gated.
- U302 PerformanceObserver — `452d4fd7685bafff96d0ea85c413e5923caf4b62`. M302-01 gated.
- U303 ReportingObserver — `0d8d196c1f36a876c27976dbf791f12976aaa624`. M303-01 gated.
- U304 document.fonts — `d5aba6e34a51349ed633ea2a73aef044e30db75f`. M304-01 gated.
- U305 navigator.locks — `c1fe750a73b252d611b00a79ec046174b069ffcb`. M305-01 gated.
- U306 navigator.storage — `79852a3aa4ddad662f51f05d865947cae93915b5`. M306-01 gated.
- U308 pictureInPictureElement — `347e138e3dd045d78f15e1059374f0e4f276ae16`. M308-01 gated.
- U309 navigator.geolocation — `a1a728da7e9bd469bece914697450394efcdcf08`. M309-01 gated.
- U310 navigator.mediaDevices — `1dd83b37ade6c4a256b07b477632b9d8a3df7172`. M310-01 gated.
- U311 navigator.bluetooth — `81db4c05dca0f3569e98e81a5b54359cd3a40173`. M311-01 gated.
- U312 navigator.usb — `47a2c7abab1442f7636dd856df61416b87fec2f3`. M312-01 gated.
- U313 navigator.serial — `03dc02a1871509c844fbe7495833d531fa69461f`. M313-01 gated.
- U314 speechSynthesis — `d6be24a03bbc84d5b4977d0a53ca7d997b7cb7ba`. M314-01 gated.
- U315 document.hasFocus — `50c5ed0e56c00827651e58efaadcc3b15c95539e`. M315-01 gated.
- U316 navigator.share — `6eafecdd91309b57c9ee27d45ab684eb585a6102`. M316-01 gated.
- U317 navigator.hid — `d3c9f4d044413ef72feb71ba1ce5053ba15d5591`. M317-01 gated.
- U318 Notification — `2f98f90e91001432336bba9c0665487f1173694d`. M318-01 gated.
- U319 navigator.permissions — `d06bffe4a4dacf68b76b068f143a9bf068cb5e1e`. M319-01 gated.
- U320 document.visibilityState — `2d85f089ef4be9a267dd684346c98a1a40a219a8`. M320-01 gated.
- U321 navigator.connection — `1984263cb609db1dd3088a70d80995548226af33`. M321-01 gated.
- U322 navigator.presentation — `884bfa8580da48e864e338e6b6858e67e5440495`. M322-01 gated.
- U323 caches (Cache API) — `0a8edab1a42ff7b27eef3a483bf285151d178efe`. M323-01 gated.
- U324 navigator.wakeLock — `73ec720e1344e19b3d8c1a779742013208353548`. M324-01 gated.
- U325 screen.orientation — `018346ce74461d89674c999a870832a00e19b386`. M325-01 gated.
- U326 requestFullscreen — `5fa7f2810950f8b7935771e0484764ecd8f11d1b`. M326-01 gated.
- U327 navigator.keyboard — `fa8413289a92bee5722875adbf6ec7e42220a4bc`. M327-01 gated.
- U328 requestPointerLock — `8a41a180f3c0750fd4ed9b824e53db2926934476`. M328-01 gated.
- U329 navigator.contacts — `4021219e09a098bd5bf534bbfbf11677fc0e4e41`. M329-01 gated.
- U330 clipboard.write — `b35acc53eeb42537fc321e6af1f1cd4b55053c4e`. M330-01 gated.
- U331 navigator.userActivation — `bead3ab7e38f388b680c3c0520843e85a7d28756`. M331-01 gated.
- U332 exitPointerLock — `55e64ad16807e2ef0c77c344529eac1b998f0fd4`. M332-01 gated.
- U333 screen.availWidth — `e25568db28be70bdf33d15ddb694a6f3bbfb7bc0`. M333-01 gated.
- U334 navigator.language — `bb64d4c86de51512e003c3b7796a83482923195e`. M334-01 gated.
- U335 elementFromPoint — `b6071f54c34fa07df8a10bd6a7d799499115e2d6`. M335-01 gated.
- U336 devicePixelRatio — `593266acf797d9b0c40f76ff8932a446baa2e673`. M336-01 gated.
- U337 navigator.cookieEnabled — `19502ec6b061df6ff3c1ccb126d6c773b5ccd946`. M337-01 gated.
- U338 document.hidden — `80d927a09d1acb848027bc24547520d93758d7db`. M338-01 gated.
- U339 window.innerWidth — `455ac949a3d5113fcf551eaadda575be1b52dbcf`. M339-01 gated.
- U340 navigator.onLine — `f9d2f68e434cfe0925fcec8b3251b8324f3cfc7d`. M340-01 gated.
- U341 document.readyState — `d7b906a50c87a050ee482a3a05aaaf974569174d`. M341-01 gated.
- U342 window.scrollX — `0c21fe8810c2fcb473226600533dd88bfcc1825c`. M342-01 gated.
- U343 navigator.hardwareConcurrency — `386bcfdaf0949a7e3181aee48e642d31c46a2acd`. M343-01 gated.
- U344 document.activeElement — `324b65927b4d15ece87fda6250fd36018bec6497`. M344-01 gated.
- U345 history.length — `8df03441447072151fd28bd1cf8351dc331cd009`. M345-01 gated.
- U346 navigator.maxTouchPoints — `5748991228c96ba40cde4e17718c912d2074137f`. M346-01 gated.
- U347 document.compatMode — `198d1d4ecbaab9f3f5e3bd953d7d74df53cd7d5a`. M347-01 gated.
- U348 location.hash — `9bba6b876949e3f2e3d61fc859580b7af0ac9a1c`. M348-01 gated.
- U349 navigator.platform — `b49b13dbcc60517dc9cd3ca31daa7cace558a625`. M349-01 gated.
- U350 document.characterSet — `3b14953b83f802932098df076374f647c16fd3d6`. M350-01 gated.
- U351 window.name — `4457a4dff8af358ebd036aee4427268e9af4f9e3`. M351-01 gated.
- U352 navigator.appName — `966eabba4bf900528c97e1408ab099b0e4554c4e`. M352-01 gated.
- U353 window.opener — `234400fb43c76b6ce0d3cab6b6906ebf2653e68f`. M353-01 gated.
- U354 navigator.vendor — `7697546b9507588c4cc6d6fdfa333cb30984bb39`. M354-01 gated.
- U355 navigator.product — `cec919d95c8499dd26c61cda5b1c14b5e1d9a123`. M355-01 gated.
- U356 document.URL — `8ec493e5005333f1115faf53c74261a0f0e644b6`. M356-01 gated.
- U357 window.frameElement — `58df312283a4ccb623fc1d476737ecb0f14b8b19`. M357-01 gated.
- U358 navigator.appCodeName — `cbbf29014fc32600349701a40c3c4989180b05e8`. M358-01 gated.
- U359 document.domain — `7d4dd8e84ebf2a37d0ac2bb54cfa17be30560ead`. M359-01 gated.
- U360 window.parent — `5a997cdf363f8a4895d260992591f806408189d6`. M360-01 gated.
- U361 navigator.appVersion — `d4b0efab94692ba125495005d7cf9b0be783d32e`. M361-01 gated.
- U362 document.referrer — `8182b98eedda9b973b8a189068450b03d0bfee23`. M362-01 gated.
- U363 window.top — `9f0c0602a6c8c4e30c0ce080accdbff01735ddfc`. M363-01 gated.
- U364 navigator.userAgent — `086aec7f5c4079b18f88400ccb91538a8adec9db`. M364-01 gated.
- U365 document.title — `f7ae6375db55148f943951e4b6d6d91c2ee2260f`. M365-01 gated.
- U366 window.self — `001aa648958203f2e457b3b9ef7e1dd9213ab75e`. M366-01 gated.
- U367 document.body — `4fcfa3f0a65e8c15425a612f12d007cbe29d1d93`. M367-01 gated.
- U368 window.frames — `2bdb33be006c23be5237531f4c0bb206adec44b4`. M368-01 gated.
- U369 document.head — `57bb6d143c5b08deb5a415253d254d2eb90175a8`. M369-01 gated.
- U370 document.documentElement — `b617e8c2a9ce1f1d952d1c62c7f4ff24d1c719ae`. M370-01 gated.
- U371 window.length — `3c74d2a134458ca33a2db986bc8499653198097b`. M371-01 gated.
- U372 navigator.plugins — `837413c00d78ed1f58a2e142c21753355140946c`. M372-01 gated.
- U373 navigator.mimeTypes — `41bbc5ea3009a80b93f20834a12351498e821e6a`. M373-01 gated.
- U374 document.implementation — `cdad8abca7428acc46b8df3f32af2ea28a60cc13`. M374-01 gated.
- U375 window.screen — `c7da03ffc72ec5555a8966b488e0bdee34497f3b`. M375-01 gated.
- U376 navigator.javaEnabled — `a517c8e3dc00ed535181d5ac431baf697792512e`. M376-01 gated.
- U377 document.defaultView — `9420623fc49e2fce5bd52bdae974a03961853ea5`. M377-01 gated.
- U378 window.external — `da673a5f0cb55cd70c17dadacfcdd0c6e38ec076`. M378-01 gated.
- U379 navigator.taintEnabled — `bb3e5ece18515465b5fe9224b03a0be1699834a4`. M379-01 gated.
- U380 document.doctype — `abc684a52db1ef59d561c58fb23262d930a6277f`. M380-01 gated.
- U381 window.statusbar — `874be216fe6531e1ac5847304f8db55a8514137b`. M381-01 gated.

Note: scheduler.postTask was already audited as U270. WebAuthn was U227. PaymentRequest was U217. Battery was U241. Vibration was U219. Gamepad was U220. visibilityState was U320. pushState was U294. userAgentData was U289. designMode was U279. cookieEnabled was U337. Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.
