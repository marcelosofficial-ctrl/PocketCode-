# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| HANDOFF-NEXT-AI.md | Cross-AI resume note on this branch only |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
Older product and contract rows live in git history. This file tracks the current queue.

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits

Through U693: INDEX blob `58eb65ec3ed0dbf1e7053ed811a24519d3ea5950`. Do not redo U244–U773. getComputedStyle, setPointerCapture, and moveBefore files already exist. U697, U700, and U701 were not issued. releasePointerCapture, elementFromPoint, location.reload, element.getHTML, setHTMLUnsafe, and parseHTMLUnsafe already have older units.

- U694 layoutWorklet — `78cd9fcb68e7c36300b4dc9464dd85600ae7c82a`. Not U688. Not the `Worker(` ban. M694-01 gated.
- U695 ViewTimeline — `ab88ed71dbf0cadc127ab9a565a715e91812e8ec`. Not U691. M695-01 gated.
- U696 orientation.unlock — `8b5e604ab2b8231a930bb3ea91a39ea673ceb08e`. Not U687. M696-01 gated.
- U698 history.back — `e601d662eb6b8d065530af4d9512c99d779b7d8e`. Not U693. M698-01 gated.
- U699 IdentityCredential — `7daec5d4fc6787bc7b9003c084895d6ce63e5d99`. Not U676 or U686. M699-01 gated.
- U702 elementsFromPoint — `bb3bff3db8ad4b18bceb5b7a842f865e5ddb5a0d`. M702-01 gated.
- U703 animationWorklet — `d2d090ecb09e30243fd6dcfbe833bd2e48276ec6`. Not U688. Not the `Worker(` ban. M703-01 gated.
- U704 history.forward — `c29ef715d2b3006deb3ec12dc109cf4f4a602842`. Not U698. M704-01 gated.
- U705 history.go — `f7f23035a7e2914f1b66ebf07838548718051663`. Not U698 or U704. M705-01 gated.
- U706 Sanitizer — `932644062b7656dfe4ed98891877f7b7c2cf0d4f`. Not U409. M706-01 gated.
- U707 setTimeout — `a369e8b66831cc387984ab83f050c89fd8140c6e`. Not U278 or U384. M707-01 gated.
- U708 setInterval — `a09ff68bf35a9ea2c851b5aff5d76d84ef3c4374`. Not U707. M708-01 gated.
- U709 location.href — `1eedda843c90b368822351ba43a7ec47c1ddcb4e`. Not U408, U401, or U400. M709-01 gated.
- U710 clearTimeout — `1d8e2f7621c02efc38e313d2d9a239b32cd76dc6`. Not U707. M710-01 gated.
- U711 clearInterval — `537661117c7c3e8526d953af5039cd7d80a99f42`. Not U708. M711-01 gated.
- U712 atob — `f5f2cb7295f8f6aab789eee536c3bc82a139c49c`. M712-01 gated.
- U713 btoa — `79f2a15c0ab5f77d45f9b1d36254dc2afaf27849`. Not U712. M713-01 gated.
- U714 URLSearchParams — `98232b2bde56fb6cb218faff51b53d4a6f44f03d`. M714-01 gated.
- U715 AbortController — `ab5d34109a0c39ceabf3c96667d7bc5d8930a660`. M715-01 gated.
- U716 FormData — `afc2b8a6169efcf190cecf361943e7efd067ee5f`. M716-01 gated.
- U717 Blob — `0ffddd4f7d4b7841027fa82b6692b0b65dd9e6a8`. Not U716. M717-01 gated.
- U718 URL constructor — `4a89ae3ab586ef8ea4754506e2fa1b55e6462a68`. Not U714. M718-01 gated.
- U719 AbortSignal — `a8ed89ba405089a8af8e88e5788a0f397e29dc2b`. Not U715. M719-01 gated.
- U720 Headers — `32cb21457ba39b705cf602aed2c9d9926abf6f1b`. M720-01 gated.
- U721 Request — `68d1bfb0218ff22257f14aa6d3fd5e2271893e2c`. Not U720. M721-01 gated.
- U722 Response — `3e4e70cb848faf3a3a1dead80fbaf0d3e08e15cd`. Not U721. M722-01 gated.
- U723 File constructor — `99213cb061d2c73fb563e29cd54993875ba06306`. Not U717. M723-01 gated.
- U724 createObjectURL — `2cf67313dfee755f8be742c23e0a4b456aa69466`. Not U718. M724-01 gated.
- U725 crypto.subtle — `16c95869f444e129b1926c0de12df8edc4ea7918`. M725-01 gated.
- U726 revokeObjectURL — `58dddd17c752e3d8e633e71730c805f1ccd5df4b`. Not U724. M726-01 gated.
- U727 getRandomValues — `09714fd13611bc85b5c5915853239519e9fdcb83`. Not U725. M727-01 gated.
- U728 clipboard.write — `bb2d3ce7047650c7afb6c9f8f7002f4315709cad`. M728-01 gated.
- U729 document.domain — `e20d89c7330adea1fab9ea315e4fdb3e7f142a31`. M729-01 gated.
- U730 document.cookie — `b34d8b0d5027c7349753d6972a963c106cf367c9`. M730-01 gated.
- U731 window.open — `8fda73be6c8a1fd5c6ea43d54e09ba986bcff281`. M731-01 gated.
- U732 geolocation — `c6642151a0190a28c186896b9c0710f03e7ca19d`. M732-01 gated.
- U733 postMessage — `01d9ecf1ca7c22a040cd6465ec6e1ebb3c3d114f`. M733-01 gated.
- U734 MessageChannel — `49a352d12a3a37a0b6c2aad0cfd7fd63ce9799e8`. Not U733. M734-01 gated.
- U735 BroadcastChannel — `29b32ec1419554f603bf49016e8efe642bdeb41e`. Not U734. M735-01 gated.
- U736 mediaDevices — `fe81a860e4358151a859b9438135ba6b7f3f2f1f`. M736-01 gated.
- U737 Notification — `663417c6e49ac6de2cb1f2d575e8a98382764939`. M737-01 gated.
- U738 permissions.query — `107e1c0364417df95151a10df4ce23eb34ee5acb`. M738-01 gated.
- U739 screen.orientation — `ae357e2be830471b4bcd3680c32ad0d7cbded46e`. M739-01 gated.
- U740 deviceMemory — `0301a9e03a72c9869402824b481ee42bcc29e992`. M740-01 gated.
- U741 hardwareConcurrency — `ad6a1cbba2a239889828fcaea423475fbcbea290`. Not U740. M741-01 gated.
- U742 connection — `17b2377a8bf82b630f9ff2c8984f14029a23ac07`. M742-01 gated.
- U743 battery — `61ac233ca21579e47a946ef64793db6d99f32885`. M743-01 gated.
- U744 vibrate — `a96b06522c2f0d367f4346846b407b91109b0e5d`. M744-01 gated.
- U745 speechSynthesis — `2810114933c7e0365a823f573b8edb85e1ee5a97`. M745-01 gated.
- U746 share — `fba0332764dd3509a947ffc8c8e3e36ff348da94`. M746-01 gated.
- U747 mediaSession — `c3c19725af15d7910618d99648ec94f036cd737a`. M747-01 gated.
- U748 fullscreenElement — `2761f0bcf54e240fe9ac9be47244199937e34b03`. M748-01 gated.
- U749 requestFullscreen — `80c5748be0f1ddbe994ef47e5d75760514d80546`. Not U748. M749-01 gated.
- U750 exitFullscreen — `ffe2db5bbb2ae43dd593289c126712545c72e5f9`. Not U749. M750-01 gated.
- U751 pictureInPicture — `91335d1355efca7ce596a9a7b48b0174de3ae7ce`. M751-01 gated.
- U752 wakeLock — `7ebbcf463d07d7a12ff0fca20603731f8c00185a`. M752-01 gated.
- U753 requestPictureInPicture — `8ad725480ddc0734fb065d9a57b46be548768eb1`. Not U751. M753-01 gated.
- U754 exitPictureInPicture — `a9c15fef84cbe2621c4ba16204afacc03e1db5c9`. Not U753. M754-01 gated.
- U755 storage manager — `ab2f9614fbfc3ef3a35d2b76ecd95d7db83f15f4`. M755-01 gated.
- U756 locks — `ec9a3adcdf4527c4f8984490f8938f52e4a4c006`. M756-01 gated.
- U757 hasFocus — `620ea35dd1ef2e91fb629f97383109ba8c7168b7`. M757-01 gated.
- U758 visibilityState — `60889cf85d04ea09bfdbc0aa840837131b616a94`. Not U757. M758-01 gated.
- U759 onLine — `e0dd4943a247aac37a2488b8accef52aa8e20535`. M759-01 gated.
- U760 devicePixelRatio — `63ef3ab52bb711ab5b05b121a35bde2c0fd7c147`. M760-01 gated.
- U761 matchMedia — `f612cab0c70784076bfd5d361f4f3034494d8621`. Not U760. M761-01 gated.
- U762 userAgent — `744d5eb1000787362dff60dcc572a80641158997`. M762-01 gated.
- U763 language — `3092bd215250eed0ea55729c60d35fd633ad8d53`. M763-01 gated.
- U764 platform — `b00551c0d52b4eba5baa04c3e875fcdd79079078`. Not U762. M764-01 gated.
- U765 screen.width — `faf31758f46f384fd204fe658822ffc36aa21df8`. M765-01 gated.
- U766 screen.height — `d420343771a5d2139e88e3f1b8708778ec1afb31`. Not U765. M766-01 gated.
- U767 innerWidth — `3fd10bc9f14f7fbebea666109d1fa0c2e4793a6b`. Not U765. M767-01 gated.
- U768 innerHeight — `deac7fc33594860257918c23fd88a11ac290d98c`. Not U766 or U767. M768-01 gated.
- U769 languages — `e867b0962e192bda933b880cbd811e7693234bf9`. Not U763. M769-01 gated.
- U770 outerWidth — `52597a8380f58c05adecc92aa1cf2fb2038869d8`. Not U767. M770-01 gated.
- U771 outerHeight — `ced6d7d8c745933d5c35d3046f680394eb7de280`. Not U768 or U770. M771-01 gated.
- U772 cookieEnabled — `5df59f202a210f52857313af6466432a4d27012b`. Not U730. M772-01 gated.
- U773 maxTouchPoints — `130d7b8986ffc7a1e263d2003467a0ab56c79cf9`. M773-01 gated.
- U774 vendor — `193ff646a8e3b96fb8c9851a0a6ec0ef06c845e1`. Not U762. M774-01 gated.
- U775 appName — `f9ac89028b132bd4b10f6dc042f0b04c489f90e1`. Not U774. M775-01 gated.
- U776 appVersion — `e7f120b3548e35693b0c6230c84a0f505859a4d7`. Not U775. M776-01 gated.
- U777 referrer — `c08e0ff8f01d11a6e9b349173d09a4ebf33b8b8c`. M777-01 gated.
- U778 product — `922be4d7cd5b82d2606ff9d3a03a224e7d86789a`. Not U774. M778-01 gated.
- U779 appCodeName — `96004cb5b9932dc1e584949994e2e1b59e50e8ac`. Not U778. M779-01 gated.
- U780 availWidth — `ab74af94c7793a6df970d27812f2157dbc9e217d`. Not U765. M780-01 gated.
- U781 availHeight — `0be67ae09ad61d9ff0969ed477ca3010134c5635`. Not U780. M781-01 gated.
- U782 colorDepth — `f913ff9e7c3879353a03fbb6f88e5807fe49be21`. M782-01 gated.
- U783 pixelDepth — `1b5a33d6e7e9e518d80fffc517737c691ee3bbbc`. Not U782. M783-01 gated.
- U784 scrollX — `829acfcaae88fd6b0a1ccd8f1f4c52f035da8f6e`. M784-01 gated.
- U785 scrollY — `5132c9ec5ceb3c0a70c536228b67baa8e92beb95`. Not U784. M785-01 gated.
- U786 screenX — `944cfab388bf4ae6f3230f4818ff873b0596096a`. M786-01 gated.
- U787 screenY — `0cfcab15ce2e5b1ada32f14d876b56fc129fffaa`. Not U786. M787-01 gated.
- U788 pageXOffset — `92207c9c470e5ddfac80b3dc6e3fecaa12c7d6a6`. Not U784. M788-01 gated.
- U789 pageYOffset — `6b3430d6673cd91b1daa2fd60b6d2be03038a22a`. Not U788. M789-01 gated.
- U790 screenLeft — `5043ec2411ca617607b8a63260e606eaeaf30d75`. Not U786. M790-01 gated.
- U791 screenTop — `5ae7c30411b23efc6abe6ad9309d7faa8461ef03`. Not U790. M791-01 gated.
- U792 visualViewport — `e26aebbf5bf7fae39c42b3701e4e457b304f4437`. M792-01 gated.
- U793 location.protocol — `0c0b4c8ba80434b110f2b30bdf2e099f1d27aa47`. Not U709. M793-01 gated.
- U794 location.host — `a4493fa6c2502084b2d73f5c659e9d1c1961a284`. Not U793. M794-01 gated.
- U795 location.hostname — `784c62a10340b3cf72b23752da555038087e41ff`. Not U794. M795-01 gated.
- U796 location.port — `79eba1cd304a89bbb48dbf268dff3b03b0f968d2`. Not U795. M796-01 gated.
- U797 location.pathname — `c7936eaa6d5af1b814d6b58b4243e0225f93710b`. Not U796. M797-01 gated.
- U798 location.search — `072f7d331c5b18fa84ce81038424a8a91fbcddbe`. Not U797. M798-01 gated.
- U799 location.hash — `97f3acf9dd034c080300ce18b3e535682f0bf41d`. Not U798. M799-01 gated.
- U800 location.origin — `831d5fd95ff8922f386c84823209c46eb76428d1`. Not U799. M800-01 gated.
- U801 document.compatMode — `4ef2a65d540e7d5395684920839115655e59efb5`. M801-01 gated.
- U802 document.characterSet — `4204f02de17b3c13490bc386831c6998fe0ee806`. Not U801. M802-01 gated.
- U803 document.title — `97b72a2d63dbaf688756b3413e8ce5dee1217a05`. M803-01 gated.
- U804 document.URL — `dca5bfcd5343ee14cb01dcfe48cd7cc8739c2f68`. Not U803. M804-01 gated.
- U805 document.lastModified — `3b42cc1cb30f432e65c108f64e7ee73e44b47901`. Not U804. M805-01 gated.
- U806 document.readyState — `99587d5df81ad82939250aca56daa63e6ebf4571`. Not U805. M806-01 gated.
- U807 document.hidden — `89c5322514980e90f340d649367485142152806f`. Not U758. M807-01 gated.
- U808 performance.now — `8568b0640efba18be8674b6667f44ecb14a68e01`. M808-01 gated.
- U809 performance.timeOrigin — `6fc56a5416268cdccfa23b043f528ec5019d9542`. Not U808. M809-01 gated.
- U810 navigator.doNotTrack — `9c3dbb9aa0c8b27d3e268966b128f86da34c52eb`. Not U762. M810-01 gated.
- U811 document.baseURI — `5de0c9f64dc3a293f1ac834a0f2ab5ff8136c2c3`. Not U804. M811-01 gated.
- U812 document.documentElement — `483b2e23f95b544ee84a2a9a515ee0ab747d1d2a`. Not U811. M812-01 gated.
- U813 document.body — `bca275b95215c75d1430633cd95c2b45f979a25e`. Not U812. M813-01 gated.
- U814 document.head — `c0fcf267084356ec91bcab8e907a41ae7aee1850`. Not U813. M814-01 gated.
- U815 document.forms — `1c3a3790b9b26be234b65a32a93141acd0d9e6c2`. Not U814. M815-01 gated.
- U816 document.images — `8216ca003128d941f6d5ae7566e18c2497786193`. Not U815. M816-01 gated.
- U817 document.links — `8559970125d7da87b147ca592ed2223f7a846080`. Not U816. M817-01 gated.
- U818 document.scripts — `54e3626b3ef309d47e03db4a3b26063ee0044ff3`. Not U817. M818-01 gated.
- U819 document.styleSheets — `64b069dab4c744a955ce63d652b2747110bc62da`. Not U818. M819-01 gated.
- U820 document.anchors — `5716ad7da651a32350ef383d72a47c5f21618789`. Not U819. M820-01 gated.
- U821 performance.getEntries — `3372720d8f7a49b949f064dcc5978c33d5c2a4e0`. Not U808. M821-01 gated.
- U822 performance.mark — `edd90e7b3bc3a9da14f14f754dbd50e0b7766ba2`. Not U821. M822-01 gated.
- U823 performance.measure — `734c16cc8996b616b2385584ca996eecafee9132`. Not U822. M823-01 gated.
- U824 performance.clearMarks — `1746572fe8d90391fffedc8b714c6416db279a08`. Not U823. M824-01 gated.
- U825 performance.clearMeasures — `d675f1612648a588eae09bf0b85a37fdd2e52a84`. Not U824. M825-01 gated.
- U826 navigator.userActivation — `aba3147887efacd24d2624640cd633a8daf1e26f`. M826-01 gated.
- U827 document.currentScript — `9541eed5ad056c2705e5c5aceef0c68454b00144`. Not U818. M827-01 gated.
- U828 performance.getEntriesByType — `be7df89d7ef004c85666a6ff6b504f2848840c68`. Not U821. M828-01 gated.
- U829 performance.getEntriesByName — `20613f78e8435b169245217ed19e1bde19842744`. Not U828. M829-01 gated.
- U830 navigator.permissions — `0f52acd3f73030242baf8cf23ea0f4250a1fd60f`. Not U738. M830-01 gated.
- U831 document.adoptNode — `bccd4f10b457eaa9303998880398cd5ccc18db0a`. M831-01 gated.
- U832 structuredClone — `0cfe48e504e54f243892be9efd3f766f6320e326`. M832-01 gated.
- U833 document.importNode — `c769f9226540c4a035890cc067a49dc968111217`. Not U831. M833-01 gated.
- U834 document.createDocumentFragment — `4483611a74804f927b88a0aa853504cc3549598a`. Not U833. M834-01 gated.
- U835 queueMicrotask — `deb66cc11d244784d97e07138e90a84bc3960a10`. Not U707. M835-01 gated.
- U836 performance.navigation — `96e23fbf68d3ba2b7e7ce85d8cdf1f3ac0727b76`. Not U821. M836-01 gated.
- U837 navigator.storage — `bc36068c1dd537c7892d6fcaa04db1c13f14f293`. Not U755. M837-01 gated.
- U838 document.createElementNS — `21e85b56e4e4ebaaa5fa315b38f3af91cc3e3287`. M838-01 gated.
- U839 document.createTextNode — `9d1f57db64da7440a4bc09c4c14be1d0cb84282f`. Not U838. M839-01 gated.
- U840 document.createComment — `092d5d743f0c42fbb007b0fa34362733abf70e54`. Not U839. M840-01 gated.
- U841 requestIdleCallback — `2a6111373ca5aeec896a13ab425328ecccfd6781`. Not U707. M841-01 gated.
- U842 performance.timing — `ad9a8f35cea2476c02d3924c7c15fec61175727b`. Not U808. M842-01 gated.
- U843 cancelIdleCallback — `49a5cdb4a23fc778e7d41c8256999b95592db5a6`. Not U841. M843-01 gated.
- U844 requestAnimationFrame — `66189e28095eeae9c540e58070e677633f6c8e80`. M844-01 gated.
- U845 MutationObserver — `ef2286c4d0e7354d4f8a873c9dbec47fed44d48e`. M845-01 gated.
- U846 IntersectionObserver — `3e9817924f2f282afda1cbd016a038745fe525fe`. Not U845. M846-01 gated.
- U847 crypto.randomUUID — `a95c8477a0275bfeb9d7339b0f30932b09ef559c`. Not U725 or U727. M847-01 gated.
- U848 TextEncoder — `81d40543802d5a6c63bc479852b5a2ce9dee56e4`. M848-01 gated.
- U849 cancelAnimationFrame — `a4a9b45d0528307ad4daf5eb4953c011ec20d8b7`. Not U844. M849-01 gated.
- U850 ResizeObserver — `99396a9cc1bf41b86f2e3e70def37141c5ecf477`. Not U845 or U846. M850-01 gated.
- U851 PerformanceObserver — `78f3c0fc1b82b61d5ea6ef87bf636013c7280aa6`. M851-01 gated.
- U852 TextDecoder — `43554f29377e4d9cc7082fec210ca10034b2e151`. Not U848. M852-01 gated.
- U853 performance.memory — `7325dab053083c9ee223c353b651d0e040717ae0`. Not U808 or U842. M853-01 gated.
- U854 fetchLater — `04f95610b02dfec2320985cd022f3726a14aaec2`. Not the fetch ban. M854-01 gated.
- U855 DOMParser — `6ed51430387659f6029f853df1d7972041b9ef88`. M855-01 gated.
- U856 XMLSerializer — `e6d67be0e9c4ec16cea483581d112e9b9ac3a09f`. Not U855. M856-01 gated.
- U857 getSelection — `c95fba74bd0ac532e1a1c35a396df96053c7b533`. M857-01 gated.
- U858 window.name — `80feee25e37b308d4eca44d2b38754a3bd02bd4a`. M858-01 gated.
- U859 history.length — `136d9afe59b4b19795527c996ee4c4dd24c45075`. Not U698, U704, or U705. M859-01 gated.
- U860 document.implementation — `a104b18c0b7bd4579fc2bc06b1980a1c91989809`. M860-01 gated.
- U861 getBoundingClientRect — `e89fce324d5e74c2dadd7c5da2aca7a46cd011ed`. M861-01 gated.
- U862 cloneNode — `8bbb314d951bc3dd789a9ee90fd7ba7dfc526229`. Not U831 or U833. M862-01 gated.
- U863 document.createAttribute — `f2e676844bb08774deb70832d4813a0966bf7d82`. Not U838. M863-01 gated.
- U864 history.state — `a9b2adffc56dac7ef9aa13503d524c1305de6327`. Not U859. M864-01 gated.
- U865 window.opener — `6d35ec95702700277d339da2b0aa1463f8c86357`. Not U731. M865-01 gated.
- U866 window.parent — `ae626c2bf59cfad34c65880c77e1b8fedae015f5`. Not U865. M866-01 gated.
- U867 document.createAttributeNS — `91fc9566f93398c69c45fe92169631cb1ead8011`. Not U863 or U838. M867-01 gated.
- U868 querySelector — `e0a1d6683bccd768216fc5923eb8c6d642f18972`. M868-01 gated.
- U869 scrollIntoView — `74bcc6134d115230824616e6904b6cb70a19813d`. M869-01 gated.
- U870 CustomEvent — `17929e14440e6328c0f8eec9f4c0e10ed7e33470`. M870-01 gated.
- U871 dispatchEvent — `d8aded43febf024b883b9d7e18aff41b4ecb4cac`. Not U870. M871-01 gated.
- U872 window.top — `06bc3ad3264df0f0174cc71559e6edcd5965a570`. Not U866 or U865. M872-01 gated.
- U873 querySelectorAll — `1855582b13ade05737c7155bb5a4a975ac007f9a`. Not U868. M873-01 gated.
- U874 getElementById — `85250df93606de8b66158c7aa0e1e553e33dec3f`. Not U868 or U873. M874-01 gated.
- U875 classList — `a48859e4284b7819b5deb1992936b028137320d6`. M875-01 gated.
- U876 dataset — `d4e438aa69d790809fa02440d6abb0f6b5d7c256`. M876-01 gated.
- U877 closest — `c9bf8d4abac2777805272e292187205b0528fef3`. Not U868. M877-01 gated.
- U878 removeEventListener — `31b7549216237b1e026cffca51af6ff9db66f672`. Not U871. M878-01 gated.
- U879 focus — `a6124e63cec60df801bf1cac60e10e944c181d51`. Not U757. M879-01 gated.

Pins unchanged. Tests/CI NOT RUN. Next: re-scan for further absent APIs not previously unitized.
