#!/usr/bin/env python3
"""Generate Part 2B job JSONs for batches 2-3 (Beach, Florida, Carolina,
Cutters, Goths, Salem, Jersey, Bunnies). Full source detail lives in
part-2b-starter-source-ledger.md; the short strings here go into per-girl READMEs."""
import json, os
OUT = "/home/hatch/workspace/xxxsl/in-game-assets/scripts"

PALS = {
 "beach-queens": {"KIT_Main": [0.98, 0.97, 0.94], "KIT_Secondary": [0.17, 0.70, 0.64],
   "KIT_Trim": [1.0, 0.44, 0.38], "KIT_Accent": [1.0, 0.44, 0.38],
   "KIT_Fourth": [0.05, 0.35, 0.33], "KIT_Metal": [0.85, 0.66, 0.16]},
 "florida-fighters": {"KIT_Main": [0.36, 0.78, 0.72], "KIT_Secondary": [0.96, 0.51, 0.13],
   "KIT_Trim": [1.0, 1.0, 1.0], "KIT_Accent": [0.85, 0.10, 0.10],
   "KIT_Fourth": [0.10, 0.35, 0.33], "KIT_Metal": [0.85, 0.66, 0.16]},
 "carolina-clotheds": {"KIT_Main": [0.29, 0.61, 0.83], "KIT_Secondary": [1.0, 1.0, 1.0],
   "KIT_Trim": [0.07, 0.16, 0.29], "KIT_Accent": [1.0, 1.0, 1.0],
   "KIT_Fourth": [0.07, 0.16, 0.29], "KIT_Metal": [0.6, 0.62, 0.65]},
 "the-cutters": {"KIT_Main": [0.04, 0.04, 0.04], "KIT_Secondary": [0.62, 0.04, 0.12],
   "KIT_Trim": [0.95, 0.95, 0.95], "KIT_Accent": [0.85, 0.10, 0.15],
   "KIT_Fourth": [0.12, 0.12, 0.13], "KIT_Metal": [0.75, 0.75, 0.78]},
 "portland-goths": {"KIT_Main": [0.07, 0.07, 0.07], "KIT_Secondary": [0.61, 0.61, 0.61],
   "KIT_Trim": [0.76, 0.65, 0.91], "KIT_Accent": [0.76, 0.65, 0.91],
   "KIT_Fourth": [0.15, 0.15, 0.17], "KIT_Metal": [0.70, 0.70, 0.75]},
 "salem-witches": {"KIT_Main": [0.05, 0.05, 0.05], "KIT_Secondary": [0.43, 0.18, 0.63],
   "KIT_Trim": [0.93, 0.90, 0.84], "KIT_Accent": [0.55, 0.25, 0.80],
   "KIT_Fourth": [0.10, 0.05, 0.15], "KIT_Metal": [0.65, 0.65, 0.70]},
 "jersey-cheerleaders": {"KIT_Main": [0.97, 0.66, 0.77], "KIT_Secondary": [1.0, 1.0, 1.0],
   "KIT_Trim": [1.0, 0.18, 0.53], "KIT_Accent": [1.0, 0.18, 0.53],
   "KIT_Fourth": [1.0, 1.0, 1.0], "KIT_Metal": [0.85, 0.66, 0.16]},
 "beverly-hills-bunnies": {"KIT_Main": [0.98, 0.98, 0.98], "KIT_Secondary": [0.85, 0.66, 0.16],
   "KIT_Trim": [0.05, 0.05, 0.05], "KIT_Accent": [1.0, 0.84, 0.20],
   "KIT_Fourth": [0.05, 0.05, 0.05], "KIT_Metal": [0.85, 0.66, 0.16]},
}
NAMES = {
 "beach-queens": "Beach Queens", "florida-fighters": "Florida Fighters",
 "carolina-clotheds": "Carolina Clothed's", "the-cutters": "The Cutters",
 "portland-goths": "Portland Goths", "salem-witches": "Salem Witches",
 "jersey-cheerleaders": "Jersey Cheerleaders",
 "beverly-hills-bunnies": "Beverly Hills Bunnies",
}
# (slug, name, fb, bb, height, hair, skin, variant, source, status, own_step)
G = {}
G["beach-queens"] = [
 ("kasumi","Kasumi","QB (starter)","SG (starter)",1.70,"black","fair","crop","SmutBase · Mustard — kasumi/Kasumi_model.blend (builder disk downloads/)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap onto this rig/kit."),
 ("ayane","Ayane","RB (starter)","PG (starter)",1.68,"green","medium","crop","SmutBase · Chrissy-Tee — ayane/Ayane_model.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("mila","Mila","WR (starter)","SF (starter)",1.70,"locs","tan","basketball","SmutBase · Mustard — mila/Mila_v1_1_2.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("momiji","Momiji","WR (starter)","Bench",1.70,"none","fair","crop","SmutBase · Darkness-Ringo — momiji/src/Momiji-Blender_model.blend (builder disk; her GTA ped is still missing — dead Mega link)","OWNED in roster.csv","Own file: Blender original owned — export and swap. Her GTA ped version is a separate missing file (dead Mega link)."),
 ("tina-armstrong","Tina Armstrong","TE (starter)","PF (starter)",1.78,"black","medium","basketball","SmutBase · Mustard — tina/src/Tina-Armstrong_model.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("rachel","Rachel","Line (starter)","C (starter)",1.82,"green","deep","basketball","SmutBase · CHERRYX3D — rachel/rachel.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("christie","Christie","Line (starter)","Bench",1.72,"locs","fair","crop","SmutBase · Mustard — renders/christie/christie_v1.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("honoka","Honoka","Starter (fills 11)","Bench",1.68,"none","medium","crop","SmutBase · Mustard — honoka/Honoka_model.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("nico","NiCo","Starter (fills 11)","Bench",1.65,"black","fair","basketball","SmutBase · Mustard — nico/NiCo_model.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
]
G["florida-fighters"] = [
 ("chun-li","Chun-Li","QB (starter)","SF (starter)",1.70,"black","fair","crop","SmutBase · Lacoux3D — chunli/Chun Li Model.blend + relinked copies (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap (her render OOMs on this VM — RAM note)."),
 ("reina","Reina","RB (starter)","PG (starter)",1.68,"green","medium","crop","SmutBase · Mokujinh — reina/src/Reina Mishima blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("mai-shiranui","Mai Shiranui","WR (starter)","Bench",1.70,"locs","tan","crop","SmutBase · Digital Hell (+ 2 GTA peds) — mai/Mai Shiranui.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("nina-williams","Nina Williams","TE (starter)","PF (starter)",1.75,"black","medium","basketball","SmutBase · Mokujinh + Free3D — nina/src/Nina_Williams_T8_v1.2b blend + Free3D V3 Poser pack (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("sindel","Sindel","Line (starter)","C (starter)",1.85,"green","deep","basketball","SmutBase · MrSmug — sindel/src/SindelBlenderFull.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("jade","Jade","Line (starter)","Bench",1.78,"locs","tan","crop","SmutBase · xzCrystal3D — jade/src/Mk11 Jade blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("tanya","Tanya","Line (starter)","Bench",1.78,"none","fair","basketball","SmutBase · Plague99 — tanya/src/Tanya MK1.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("jacqui-briggs","Jacqui Briggs","Starter (fills 11)","Bench",1.75,"black","medium","crop","SmutBase · xzCrystal3D — jacqui/src/Jacqui blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("julia-chang","Julia Chang","Starter (fills 11)","Bench",1.70,"green","tan","crop","SmutBase · Mokujinh — julia/src/Julia-Chang_model.blend (builder disk)","OWNED in roster.csv","Own file: SmutBase blend on builder disk — export and swap."),
 ("cassie-cage","Cassie Cage","Starter (fills 11)","Bench",1.72,"locs","fair","basketball","SmutBase · Mustard — cassie/src/cassie_cage_v1.blend, 1.18 GB (builder disk)","OWNED in roster.csv","Own file: this VM OOMs on her 1.18 GB file — bigger-RAM export pass owed. Swap when exported."),
]
G["carolina-clotheds"] = [
 ("spyactress","SpyActress","QB (starter)","Bench",1.70,"black","fair","crop","Stock GTA 5 ped u_f_y_spyactress — owned as GTA ped pack on builder disk (builds/gta_batch_1/ staging)","OWNED in roster.csv","Own file: GTA stock ped — needs the CodeWalker/Sollumz ped pass (Marquis go-ahead owed). Swap when converted."),
 ("skater","Skater","RB (starter)","Rotation",1.68,"green","medium","crop","Stock GTA 5 ped a_f_y_skater_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("vinewood-01","Vinewood 01","WR (starter)","Bench",1.72,"locs","tan","crop","Stock GTA 5 ped Vinewood 01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("bevhills-01","BevHills 01","WR (starter)","Bench",1.70,"none","fair","crop","Stock GTA 5 ped BevHills 01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("tennis","Tennis","TE (starter)","Rotation",1.72,"black","medium","basketball","Stock GTA 5 ped a_f_y_tennis_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("fatcult-01","FatCult 01","Line (starter)","Bench",1.75,"green","deep","basketball","Stock GTA 5 ped FatCult 01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("fatwhite-01","FatWhite 01","Line (starter)","Rotation",1.75,"locs","fair","basketball","Stock GTA 5 ped FatWhite 01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("soucent-m-01","SouCent M 01","Line (starter)","Rotation",1.78,"none","medium","basketball","Stock GTA 5 ped a_f_m_soucent_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("fitness-02","Fitness 02","Line (starter)","Bench",1.75,"black","tan","basketball","Stock GTA 5 ped Fitness 02 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("genhot-01","GenHot 01","Power/extra (starter)","Rotation",1.72,"green","fair","crop","Stock GTA 5 ped GenHot 01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("eastsa-03","EastSA 03","Power/extra (starter)","Rotation",1.70,"locs","medium","crop","Stock GTA 5 ped EastSA 03 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("business-02","Business 02","Bench","PG (starter)",1.70,"none","fair","basketball","Stock GTA 5 ped a_f_y_business_02 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("runner","Runner","Bench","SG (starter)",1.68,"black","medium","basketball","Stock GTA 5 ped a_f_y_runner_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("fitness-01","Fitness 01","Bench","SF (starter)",1.72,"green","tan","basketball","Stock GTA 5 ped a_f_y_fitness_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("soucent-03","SouCent 03","Bench","PF (starter)",1.75,"locs","deep","basketball","Stock GTA 5 ped a_f_y_soucent_03 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
 ("fatbla-01","FatBla 01","Bench","C (starter)",1.78,"none","fair","basketball","Stock GTA 5 ped a_f_m_fatbla_01 — GTA ped pack on builder disk","OWNED in roster.csv","Own file: GTA stock ped — CodeWalker pass owed (Marquis go-ahead)."),
]
G["the-cutters"] = [
 ("serana","Serana","QB (proposed)","PG (proposed)",1.72,"black","fair","crop","Sketchfab — Serana the Vampire (Skyrim), rigged, in flight (registry tag)","IN FLIGHT registry tag — NOT owned (Sketchfab run dead)","Own file: Sketchfab download run DEAD — unblock = Sketchfab sign-in/token."),
 ("jeanette-voerman","Jeanette Voerman","RB (proposed)","SG (proposed)",1.68,"green","medium","crop","Sketchfab · Scou3er — Jeanette Voerman (VtM: Bloodlines), in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("shalltear-bloodfallen","Shalltear Bloodfallen","WR (proposed)","SF (proposed)",1.70,"locs","tan","crop","Sketchfab · Shizu — Shalltear Bloodfallen (Overlord), in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("vampire-kling","Vampire (kling)","WR (proposed)","Bench",1.70,"none","fair","crop","Sketchfab · verena stabel (@kling) — Vampire, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("vampire-girl-karma","Vampire Girl (Karma)","TE (proposed)","PF (proposed)",1.72,"black","medium","basketball","Sketchfab · Karma (@peepelss2) — Vampire girl, in flight (probably one girl with Vampire Remade — two versions, one slot)","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed. Vampire Remade (Karma) is the alternate version of this same girl, not a second girl."),
 ("ninja-vampire-girl","Ninja Vampire-girl","Line (proposed)","Bench",1.70,"green","tan","crop","Sketchfab · Woroking — Ninja Vampire-girl, CC BY-ND (download only, no edits), in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed. Licence note: CC BY-ND — no derivative edits to her own mesh."),
 ("claudia","Claudia","Line (proposed)","C (proposed)",1.75,"locs","fair","basketball","MMD · NekaSan — Claudia, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + MMD-to-Blender conversion owed."),
 ("e-girl-vamp-2","E-Girl Vamp 2.0","Line (proposed)","Bench",1.68,"none","medium","basketball","MMD · AnaeaVampireMMD — E-Girl Vamp 2.0, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("bloody-queen","Bloody Queen","Starter (proposed)","Bench",1.72,"black","deep","crop","MMD · AnaeaVampireMMD — Bloody Queen, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("satanic-witch","Satanic Witch","Starter (proposed)","Bench",1.75,"green","fair","crop","MMD — Satanic Witch, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("werewolf-girl","Werewolf Girl","Starter (proposed)","Bench",1.78,"locs","tan","basketball","MMD · Shuriisa — werewolf/zombie/vampire pack (pack zombie + vampire girls are bench depth in the same file), queued","QUEUED registry tag — NOT owned","Own file: MMD pack — download + conversion owed; pack also holds the zombie + vampire bench girls."),
 ("aiwen","Aiwen","Starter (proposed)","Bench",1.75,"green","fair","crop","Sketchfab, free — Gerudo total Dec 6, 2026 (exact model URL to confirm at download)","NOT owned — free Gerudo pick","Own file: Sketchfab free download — confirm exact model URL at download. Gerudo assignment LOCKED Dec 6, 2026: Aiwen -> The Cutters."),
]
G["portland-goths"] = [
 ("vyra","VYRA","QB (proposed)","PG (proposed)",1.70,"black","fair","crop","Sketchfab · Atahan3D — VYRA // The Thorn Doll, in flight","IN FLIGHT registry tag — NOT owned (Sketchfab run dead)","Own file: Sketchfab sign-in/token needed."),
 ("velixia","VELIXIA","RB (proposed)","SG (proposed)",1.68,"green","medium","crop","Sketchfab · Atahan3D — VELIXIA // The Pink Skull Siren, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("mora","Mora","WR (proposed)","SF (proposed)",1.70,"locs","tan","crop","Sketchfab · MoraAzul — Mora, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("spectral-goth-punk","Spectral Goth Punk","WR (proposed)","Bench",1.72,"none","fair","crop","Sketchfab · muaaz.asim — Stylized Spectral Goth Punk, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("cat-girl","Cat Girl","TE (proposed)","PF (proposed)",1.70,"black","medium","basketball","Registry-tagged, in flight (maker not stated in TEAM_GROUPINGS/registry excerpt — confirm at download)","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed; confirm maker at download."),
 ("nocturna","Nocturna","Line (proposed)","Bench",1.75,"green","deep","basketball","Sketchfab · EnotoButerbrodo — Nocturna, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("anna-blue","Anna Blue","Line (proposed)","Bench",1.68,"locs","fair","crop","Sketchfab · Seraphim Sarov (CC) — Anna Blue fan art (low-poly), in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("ikumi-pastel-goth","Ikumi Pastel Goth","Line (proposed)","C (proposed)",1.70,"none","medium","basketball","MMD · LunarPhases — Ikumi Pastel Goth, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("tda-pastel-girl","TDA Pastel Girl","Starter (proposed)","Bench",1.68,"black","tan","crop","MMD · mikumikudence — TDA Pastel Girl, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("pastel-winter-aoki","Pastel Winter Aoki","Starter (proposed)","Bench",1.70,"green","fair","crop","MMD · TentaInk — Pastel Winter Aoki, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("arisa","Arisa","Starter (proposed)","Bench",1.72,"locs","medium","basketball","MMD · PantheonMMD / skates99 — Arisa, queued","QUEUED registry tag — NOT owned","Own file: MMD source — download + conversion owed."),
 ("amazon-warrior","Amazon Warrior","Center (proposed)","C (proposed)",1.85,"black","deep","basketball","Vinish, free CC BY — gallery pick (Dec 6 overlap audit). Roster has only a GAP type row, not this girl","NOT owned — free gallery pick; direct file URL to confirm at download","Own file: Vinish free download — confirm direct file URL on the Vinish athletes page, then swap her own mesh in."),
]
G["salem-witches"] = [
 ("shadowheart","Shadowheart","QB (proposed)","PG (proposed)",1.70,"black","fair","crop","SmutBase · Mustard — shadowheart/src/Shadowheart_model.blend — PARTIAL (27/28 textures; one alt-hair UDIM set NOT-YET-FILED)","OWNED in registry, unassigned (TEAMS.md first member)","Own file: SmutBase blend on builder disk — export and swap; one alt-hair texture link fix owed."),
 ("morwenna","Morwenna","RB (proposed)","SG (proposed)",1.72,"green","medium","crop","Sketchfab · Atahan3D — MORWENNA // The Pale Widow, in flight","IN FLIGHT registry tag — NOT owned (Sketchfab run dead)","Own file: Sketchfab sign-in/token needed."),
 ("kalestra","Kalestra","WR (proposed)","SF (proposed)",1.70,"locs","tan","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("vaesmira","VAESMIRA","WR (proposed)","Bench",1.72,"none","fair","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("duskella","DUSKRELLA","TE (proposed)","PF (proposed)",1.75,"black","medium","basketball","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("scarlet-witch","Scarlet Witch","Line (proposed)","Bench",1.72,"green","deep","basketball","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("swamp-witch","Swamp Witch","Line (proposed)","Bench",1.75,"locs","fair","basketball","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("ice-witch","Ice Witch","Line (proposed)","C (proposed)",1.72,"none","medium","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("evil-witch","Evil Witch","Starter (proposed)","Bench",1.70,"black","tan","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("witch-2","Witch 2","Starter (proposed)","Bench",1.68,"green","fair","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("anna-frolovas-witch","Anna Frolova's Witch","Starter (proposed)","Bench",1.72,"locs","medium","basketball","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
 ("voodo-woman","Voodo Woman","Starter (proposed)","Bench",1.75,"none","deep","crop","Registry-tagged, in flight","IN FLIGHT registry tag — NOT owned","Own file: Sketchfab sign-in/token needed."),
]
G["jersey-cheerleaders"] = [
 ("loading-girl","Loading Girl (Startup Girl / sgirl)","Center (gallery)","C (proposed)",1.80,"black","fair","crop","GTA5-Mods, FREE — https://www.gta5-mods.com/player/loading-girl-model — by thebegin10, 36.1 MB, GTA 5 add-on ped (mp_f_freemode skeleton)","NOT owned — free gallery pick","Own file: GTA5-Mods free download + CodeWalker ped pass owed."),
 ("yukino-thicc","Yukino Thicc (DOAXVV)","TE (gallery)","PF (proposed)",1.72,"green","medium","crop","GTA5-Mods, FREE — https://www.gta5-mods.com/player/doaxvv-yukino-thicc-topless-add-on-ped — by Sergio Van Dyk, DOAXVV add-on ped","NOT owned — free gallery pick","Own file: GTA5-Mods free download + CodeWalker ped pass owed."),
 ("genesis-9-base","Genesis 9 Base Feminine","Center (jersey-a.md §1A)","C (proposed)",1.81,"locs","tan","basketball","Daz 3D — Genesis 9 Starter Essentials, $0 — https://www.daz3d.com/genesis-9-starter-essentials — Muscular Mass shape scaled to 181 cm","NOT owned — free substitute, COUNTED conditional (jersey-a.md)","Own file: Daz free download; game use needs the Interactive-Licence ($50) call from Marquis + G9-to-Blender FBX conversion."),
 ("gerudo-tp-woman","Gerudo TP Woman","Starter (proposed)","PF (proposed)",1.78,"black","medium","crop","Sketchfab, free — Gerudo total Dec 6, 2026 (exact model URL to confirm at download)","NOT owned — free Gerudo pick","Own file: Sketchfab free download — confirm exact model URL at download. Gerudo assignment LOCKED Dec 6, 2026: Gerudo TP woman -> Jersey Cheerleaders."),
]
G["beverly-hills-bunnies"] = [
 ("female-athlete","Female Athlete","QB (proposed)","PG (proposed)",1.72,"black","fair","crop","Grab3D, FREE CC0 — https://grab3d.com/models/characters/female-athlete/","NOT owned — free gallery pick","Own file: Grab3D free download."),
 ("tamaki","Tamaki (DOA6)","RB (proposed)","SG (proposed)",1.68,"green","medium","crop","GTA5-Mods, FREE — https://www.gta5-mods.com/player/tamaki-dead-or-alive-6 — DOA6 add-on ped","NOT owned — free gallery pick","Own file: GTA5-Mods free download + CodeWalker ped pass owed."),
 ("larisa","Larisa","WR (proposed)","SF (proposed)",1.70,"locs","tan","crop","Sketchfab · Veterock, FREE — https://sketchfab.com/3d-models/none-750a49cadf9449bcae67403943c07b6c","NOT owned — free gallery pick (Sketchfab run dead)","Own file: Sketchfab sign-in/token needed."),
 ("nova","Nova","WR (proposed)","Bench",1.72,"none","fair","crop","Sketchfab · Massimo Javer, FREE — https://sketchfab.com/3d-models/nova-game-ready-rigged-female-characte","NOT owned — free gallery pick (Sketchfab run dead)","Own file: Sketchfab sign-in/token needed."),
 ("rigged-runner","Rigged Runner","TE (proposed)","PF (proposed)",1.75,"black","medium","basketball","Free3D / CGStudio, FREE download listed — https://free3d.com/fr/premium-3d-models/rigged-runner — verify at download (listed under premium section)","NOT owned — free gallery pick","Own file: Free3D download — verify free status at download."),
 ("swimsuit-a-pose","Swimsuit Female A-pose","Flex / bench","Bench",1.70,"green","tan","crop","Sketchfab, FREE — https://sketchfab.com/3d-models/swimsuit-female-character-a-pose-60458 — red hair","NOT owned — free gallery pick (Sketchfab run dead)","Own file: Sketchfab sign-in/token needed."),
]

for slug, girls in G.items():
    job = {"team_slug": slug, "team_name": NAMES[slug], "palette": PALS[slug],
           "carolina": slug == "carolina-clotheds",
           "girls": [{"slug": s, "name": n, "fb": fb, "bb": bb, "height": h,
                      "hair": hr, "skin": sk, "variant": v, "source": src,
                      "status": st, "own_step": ow}
                     for (s, n, fb, bb, h, hr, sk, v, src, st, ow) in girls]}
    p = os.path.join(OUT, f"part2b-job-{slug}.json")
    json.dump(job, open(p, "w"), indent=1)
    print("wrote", p, len(girls), "girls")
print("TOTAL girls in batches 2-3:", sum(len(v) for v in G.values()))
