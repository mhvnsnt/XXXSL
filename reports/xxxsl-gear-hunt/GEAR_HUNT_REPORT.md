# XXXSL gear hunt expansion — 2026-12-11

User approved CGTrader free helmets/goggles ("really high quality"), asked where from / how find more, plus WWE 2K and open/closed-source sports pieces. Free only, nothing bought, no credential cards. No repo push (parent lands batched direct-push).

## Answer for user: where those came from
CGTrader (cgtrader.com), free-3d-models sports/equipment listings, downloaded with saved cgtrader login in live browser. Quality is high because listings are PBR game-ready with 1K/2K/4K texture sets (verified in archive below), unlike low-poly placeholders. Find more: CGTrader Free 3D Models > Sports > Equipment, filter FREE (not "free in subscription"), sort popular/recent, pick by picture. Same pattern other sports categories.

## In hand / verified this lane
- Football Helmet CGTrader FREE, Helmet_Files.rar 99,459,835 B SHA256 5be75262…35b, in ~/workspace/xxxsl-zero-slot/files/. Archive verified: FBX+OBJ, PBR textures 1024/2K/4K (BaseColor/Normal/Roughness/Metallic/AO/Opacity). Picture: https://media.cgtrader.com/variants/U37rcbhGi1WhR9cYCYGbXd2T/a26e47dab5f2d22c43d6c5ce4b4b46ecc30c70918878397cba1a10c1e35d7bfc/Football%20Helmet.jpg
- AMERICAN FOOTBALL HELMET CGTrader FREE, helmet.obj.zip 4,242,749 B SHA256 23107d66…1a0, bucshelmet.obj 17.3 MB inside. Note team-branded name inside file; retexture/remove branding before use. Picture: https://media.cgtrader.com/variants/Rzd3CWTYDe73Mnf22mML9wCL/a26e47dab5f2d22c43d6c5ce4b4b46ecc30c70918878397cba1a10c1e35d7bfc/helmet2.jpg
- Deluxe Swimming Goggles CGTrader FREE 20,731,719 B SHA256 c9811228…8c8. Picture: https://media.cgtrader.com/variants/6XuNLz2i5WXq5MwFSokB2T3p/a26e47dab5f2d22c43d6c5ce4b4b46ecc30c70918878397cba1a10c1e35d7bfc/Preview%201.jpg
- lunettes de bain swim goggles FBX FREE 438,016 B SHA256 9494d73d…549.
- Face paint Nanami/Anemi, low-poly helmet/elbow placeholders: see ../xxxsl-zero-slot/ZERO_SLOT_REPORT.md, pictures copied to pictures/.

## Held material checked first
- Repo local clone in-game-assets/sources/: 49 source dirs incl. 3dassets cleats/hockey-gloves/knee-elbow-pads/mouthguard/receiver-gloves/shin-guards/shoulder-pads/stadium-helmet (small GLBs, low-poly placeholders below quality floor), vinish football helmet/gloves, ashlane hair/gloves/wristbands/masks, quaternius base/modular outfits.
- WWE2K/Tekken research held: ~/workspace/xxxsl-testing-grounds/research/{wwe2k,tekken}/ STRUCTURE+MANIFEST only (structure documentation, no assets). Prior summary: wwe2k-cak catalogue 197 entries, 50 CAS jtables part tables, wwe2k women GLBs, tekken7 34 parts in repo — not present in this local clone tree checked; parent verify on origin/main before reporting counts.
- Prior hunt doc in clone: parts-assets-hunt-opensource.md (2026-12-06) full per-part table CC0/CC BY sources.

## WWE 2K tools (modding community, structure/method)
- CakeTools (Pro Wrestling Mods, free Patreon posts): opens bakedfileXX.cak, extract folders/MDL, bake custom CAK. v1.03 + CakeHook + io_wwe_mdl Blender script bundle: https://www.patreon.com/PWMods/posts/caketools-v1-03-83507753 ; 2023 beta https://www.patreon.com/PWMods/posts/caketools-2023-81723912
- ARC Multipurpose I/O Tool: recursive PAC/texture archive I/O, Oodle/Zlib — listed https://velocityra.github.io/awesome-game-file-format-reversing/games/0-9-a/
- Older era: PacEditor/PacTool free, X-Packer/X-Rey paid, Anatomizer free — https://smacktalks.org/forums/topic/67375-info-thread-mod-index-pofomoveset-repo-tools-resources-and-tutorials/
- Ripping guide summary: https://rentry.co/wsebr (CakeTools for roster, NinjaRipper paid for CAW)
Position delivered previously stands: study structure/taxonomy/methods, implement in XXXSL code; do not copy commercial meshes/textures into game. User disagreement live — parent handle plainly, no absence claims. Practical route: use CAS part taxonomy (already in parts system), build/buy-free equivalent pieces per slot (hair, face paint, elbow pads, wrist, gloves) from CGTrader/RenderHub/SmutBase/DeviantArt free quality sources.

## Open-source / free sports gear found
- Vinish Soccer pack CC BY 4.0, 12 models, cleats/balls/training goal/flag/dugout/cones: https://vinish.dev/free-3d-models/soccer (1,635–67,332 tris, GLB, no login; download buttons need browser click — parent job)
- Vinish helmets CC BY (football helmet Face_Mask/Chin_Strap nodes) per prior hunt.
- 3DAssets.dev CC0 stadium/hockey kits: low-poly (648–1.8k tris), below Street League floor, placeholders/props only. Also AI-generated geometry noted on skate pack — avoid per AI-statue ban.
- Quaternius CC0 base/modular outfits, Kenney CC0 — held already.

## Browser jobs for parent (saved cgtrader login, FREE only, click human-checks, no cards)
Visual catalogue browse CGTrader free sports/equipment page by page, pick by picture, quality PBR only. Verified free candidates:
1. Football helmet f3 https://www.cgtrader.com/free-3d-models/sports/equipment/football-helmet-f3 (OBJ/FBX, UV unwrapped)
2. Soccer Ball and GoalPosts https://www.cgtrader.com/free-3d-models/sports/game/soccer-ball-and-goalposts-66af83bb-0a63-4ff5-b372-c3dc9c7c85c5 (22,356 polys, FBX/GLTF)
3. PBR Bracelet https://www.cgtrader.com/free-3d-models/various/various-models/pbr-bracelet (wrist slot)
4. Jan lingerie https://www.cgtrader.com/free-3d-models/character/clothing/jan-lingerie
5. Latex clothing mask character https://www.cgtrader.com/free-3d-models/character/woman/latex-clothing-mask-character
6. Browse free: baseball glove/helmet/bat, basketball hoop/ball, hockey goalie mask/gloves/pads, boxing gloves, golf clubs/bag, tennis racket, volleyball, rugby helmet/ball, goalkeeper gloves, cleats (avoid branded Adidas/Nike scans, avoid 3D-print STL pendants, avoid "free in subscription" paid).
7. Vinish soccer + helmets GLB downloads (no login).
RenderHub makeup Lana/Kk Kate/Emma queued tomorrow (5/day cap spent Dec 11).

## Gaps honest
Quality free elbow pads, arm sleeves, receiver gloves, golf/fighting gear: no verified quality free file yet scripted; browser visual browse is settling route. Paid leads exist (sports equipment 11-sport PBR pack, baseball essentials $40) — no buy without explicit buy word.
