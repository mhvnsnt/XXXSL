#!/usr/bin/env python3
"""Fork 3D Fighter's character-select scene into the Locker scene.

Boss's ready-made rule (2026-12-04): UI comes from the game sources on hand.
This is the same fork as league/creation/fork_select_scene.py - same source
scene (modules/fighter3d/scenes/character_select.tscn), same frame, portrait
grid, preview stage and info panel - with the side panel swapped for the
Locker tabs: Attire / Accessories / Gear (the three mix-and-match systems,
ATTIRE_SYSTEM.md), Outfits (saved full outfits), Stats (Locker re-tune,
STATS_SYSTEM.md decision 5) and Package (her one character package + BJJ
gi rank, BJJ_GI_SYSTEM.md). Dynamic rows are built by locker.gd, the same
way the source select screen builds its tiles.
Re-run after pulling a newer fighter3d select scene to re-base the fork.
"""
import os, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
SRC = os.path.join(ROOT, "modules", "fighter3d", "scenes", "character_select.tscn")
DST = os.path.join(ROOT, "league", "locker", "locker.tscn")

PANEL = '''
[node name="LockerPanel" type="PanelContainer" parent="Margin/VBox/Main"]
layout_mode = 2
custom_minimum_size = Vector2(430, 0)
size_flags_horizontal = 3
theme_override_styles/panel = SubResource("InfoPanel")

[node name="LockerTabs" type="TabContainer" parent="Margin/VBox/Main/LockerPanel"]
unique_name_in_owner = true
layout_mode = 2

[node name="Attire" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="AttireNote" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Attire"]
layout_mode = 2
text = "System 1 of 3 - ATTIRE. A set dresses her in one look; every piece also toggles on its own below. Nude = attire off (accessories and gear stay as set)."
autowrap_mode = 2

[node name="SetsBox" type="HBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Attire"]
unique_name_in_owner = true
layout_mode = 2
theme_override_constants/separation = 6

[node name="AttireScroll" type="ScrollContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Attire"]
layout_mode = 2
size_flags_vertical = 3

[node name="AttirePieces" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Attire/AttireScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 4

[node name="Accessories" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="AccNote" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Accessories"]
layout_mode = 2
text = "System 2 of 3 - ACCESSORIES. Its own system: jewelry, hats, glasses, belts, hair styles, weapons. Worn with any attire - including none."
autowrap_mode = 2

[node name="AccScroll" type="ScrollContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Accessories"]
layout_mode = 2
size_flags_vertical = 3

[node name="AccPieces" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Accessories/AccScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 4

[node name="Gear" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="GearNote" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Gear"]
layout_mode = 2
text = "System 3 of 3 - SPORTS GEAR. Separate from accessories: gloves, boots, shoulder pads, harness. Any piece with any attire - helmet with no uniform is legal."
autowrap_mode = 2

[node name="GearScroll" type="ScrollContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Gear"]
layout_mode = 2
size_flags_vertical = 3

[node name="GearPieces" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Gear/GearScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 4

[node name="Outfits" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="OutfitNote" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits"]
layout_mode = 2
text = "A full outfit = one saved combination across all three systems. She can hold as many as you save."
autowrap_mode = 2

[node name="SaveRow" type="HBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="OutfitName" type="LineEdit" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits/SaveRow"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
placeholder_text = "Outfit name"

[node name="SaveOutfitBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits/SaveRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Save Outfit"

[node name="OutfitList" type="ItemList" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits"]
unique_name_in_owner = true
layout_mode = 2
size_flags_vertical = 3

[node name="ApplyRow" type="HBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="ApplyOutfitBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits/ApplyRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Apply Selected"

[node name="DeleteOutfitBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits/ApplyRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Delete Selected"

[node name="ResetLookBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits/ApplyRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Shipped Look"

[node name="OutfitState" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Outfits"]
unique_name_in_owner = true
layout_mode = 2
autowrap_mode = 2

[node name="Stats" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="StatsNote" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Stats"]
layout_mode = 2
text = "Re-tune is free in the Locker and her sport lines re-derive instantly. Her build locks while a match series runs. Saves land in her locker profile - the shipped line never changes."
autowrap_mode = 2

[node name="StatGrid" type="GridContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
columns = 3

[node name="LockLabel" type="Label" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
autowrap_mode = 2

[node name="SaveStatsBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
text = "Save Re-tune"

[node name="ResetStatsBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
text = "Back to Shipped Line"

[node name="Package" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="PackageScroll" type="ScrollContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Package"]
layout_mode = 2
size_flags_vertical = 3

[node name="PackageBox" type="VBoxContainer" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Package/PackageScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 4

[node name="OpenCreationBtn" type="Button" parent="Margin/VBox/Main/LockerPanel/LockerTabs/Package"]
unique_name_in_owner = true
layout_mode = 2
text = "Open in Creation Suite (morphs / teams / roster)"
'''

def main():
    text = open(SRC).read()
    text = text.replace(
        '[ext_resource type="Script" path="res://modules/fighter3d/scripts/ui/character_select.gd" id="1_select"]',
        '[ext_resource type="Script" path="res://league/locker/locker.gd" id="1_cr"]\n'
        '[ext_resource type="Texture2D" path="res://modules/fighter3d/assets/ui/wallpaper.png" id="2_wp"]')
    text = text.replace('script = ExtResource("1_select")', 'script = ExtResource("1_cr")')
    text = text.replace('[node name="CharacterSelect" type="Control"]',
                        '[node name="Locker" type="Control"]')
    text = text.replace('text = "SELECT YOUR FIGHTER"', 'text = "LOCKER"')
    # keep the 3D preview from being squeezed out by the extra panel
    text = text.replace('[node name="Preview" type="SubViewportContainer" parent="Margin/VBox/Main"]\nlayout_mode = 2',
        '[node name="Preview" type="SubViewportContainer" parent="Margin/VBox/Main"]\nlayout_mode = 2\ncustom_minimum_size = Vector2(340, 0)')
    # wrap the portrait grid in a scroll box (16 girls overflow their grid)
    text = text.replace('''[node name="Roster" type="GridContainer" parent="Margin/VBox/Main"]''',
        '''[node name="RosterScroll" type="ScrollContainer" parent="Margin/VBox/Main"]
layout_mode = 2
custom_minimum_size = Vector2(210, 0)
custom_minimum_size = Vector2(320, 0)
size_flags_vertical = 3

[node name="Roster" type="GridContainer" parent="Margin/VBox/Main/RosterScroll"]''')
    text = text.rstrip() + "\n" + PANEL
    with open(DST, "w") as f:
        f.write(text)
    print("forked", SRC, "->", DST)

if __name__ == "__main__":
    sys.exit(main())
