#!/usr/bin/env python3
"""Fork 3D Fighter's character-select scene into the Creation Suite scene.

Boss's rule (2026-12-04): UI comes from the game sources on hand, not
hand-built. This script reads modules/fighter3d/scenes/character_select.tscn
(theirs, shipped and working) and writes league/creation/creation.tscn with:
  - root renamed CreationSuite, script swapped to creation.gd
  - title set to CREATION SUITE
  - the portrait Roster grid wrapped in a scroll box (16 girls > their grid)
  - a fourth column, the Create panel (their InfoPanel style), holding the
    Morph / Stats / Build Team / Roster tabs whose dynamic content the
    script builds - the same way their select screen builds its tiles.
Re-run after pulling a newer fighter3d select scene to re-base the fork.
"""
import os, sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
SRC = os.path.join(ROOT, "modules", "fighter3d", "scenes", "character_select.tscn")
DST = os.path.join(ROOT, "league", "creation", "creation.tscn")

PANEL = '''
[node name="CreatePanel" type="PanelContainer" parent="Margin/VBox/Main"]
layout_mode = 2
custom_minimum_size = Vector2(430, 0)
size_flags_horizontal = 3
theme_override_styles/panel = SubResource("InfoPanel")

[node name="CreateTabs" type="TabContainer" parent="Margin/VBox/Main/CreatePanel"]
unique_name_in_owner = true
layout_mode = 2

[node name="Morph" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="SaveRow" type="HBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="VariantName" type="LineEdit" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph/SaveRow"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
placeholder_text = "Variant name"

[node name="VariantTeam" type="OptionButton" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph/SaveRow"]
unique_name_in_owner = true
layout_mode = 2

[node name="SaveVariantBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph/SaveRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Save Variant"

[node name="ResetBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph/SaveRow"]
unique_name_in_owner = true
layout_mode = 2
text = "Reset"

[node name="MorphScroll" type="ScrollContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph"]
layout_mode = 2
size_flags_vertical = 3

[node name="MorphBox" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Morph/MorphScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 4

[node name="Stats" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="StatsNote" type="Label" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Stats"]
layout_mode = 2
text = "Core line, 0-100 (decided rules). Edits save into a variant - her shipped line never changes."
autowrap_mode = 2

[node name="StatGrid" type="GridContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
columns = 3

[node name="SaveStatsBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Stats"]
unique_name_in_owner = true
layout_mode = 2
text = "Save Stats as Variant"

[node name="Build Team" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="TeamName" type="LineEdit" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team"]
unique_name_in_owner = true
layout_mode = 2
placeholder_text = "New team name"

[node name="PickRow" type="HBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team"]
layout_mode = 2
size_flags_vertical = 3
theme_override_constants/separation = 6

[node name="PoolList" type="ItemList" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team/PickRow"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3

[node name="MoveBtns" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team/PickRow"]
layout_mode = 2

[node name="AddBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team/PickRow/MoveBtns"]
unique_name_in_owner = true
layout_mode = 2
text = "Add >"

[node name="RemoveBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team/PickRow/MoveBtns"]
unique_name_in_owner = true
layout_mode = 2
text = "< Remove"

[node name="SquadList" type="ItemList" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team/PickRow"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3

[node name="SaveTeamBtn" type="Button" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team"]
unique_name_in_owner = true
layout_mode = 2
text = "Save Custom Team"

[node name="CustomTeamsLabel" type="Label" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Build Team"]
unique_name_in_owner = true
layout_mode = 2
autowrap_mode = 2

[node name="Roster" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="RosterNote" type="Label" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Roster"]
layout_mode = 2
text = "League roster table (junior-hockey-sim pattern): change a girl's team in her row - it saves as an override, the shipped roster never changes."
autowrap_mode = 2

[node name="RosterScroll" type="ScrollContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Roster"]
layout_mode = 2
size_flags_vertical = 3

[node name="RosterRows" type="VBoxContainer" parent="Margin/VBox/Main/CreatePanel/CreateTabs/Roster/RosterScroll"]
unique_name_in_owner = true
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 2
'''

def main():
    text = open(SRC).read()
    text = text.replace(
        '[ext_resource type="Script" path="res://modules/fighter3d/scripts/ui/character_select.gd" id="1_select"]',
        '[ext_resource type="Script" path="res://league/creation/creation.gd" id="1_cr"]\n'
        '[ext_resource type="Texture2D" path="res://modules/fighter3d/assets/ui/wallpaper.png" id="2_wp"]')
    text = text.replace('script = ExtResource("1_select")', 'script = ExtResource("1_cr")')
    text = text.replace('[node name="CharacterSelect" type="Control"]',
                        '[node name="CreationSuite" type="Control"]')
    text = text.replace('text = "SELECT YOUR FIGHTER"', 'text = "CREATION SUITE"')
    # NOTE: their wallpaper.png art exists in modules/fighter3d/assets/ui but
    # this VM's import cache has no ctex for it, so the fork keeps the source
    # scene's own ColorRect backdrop. Re-run an editor import to enable it.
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
