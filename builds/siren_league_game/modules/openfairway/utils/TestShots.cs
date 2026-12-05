using Godot.Collections;

/// <summary>
/// Centralized repository of test shot file paths.
/// Single source of truth for all test shot JSON files.
/// </summary>
public static class TestShots
{
    public static readonly Dictionary<string, string> Shots = new()
    {
        { "Drive", "res://modules/openfairway/assets/data/drive_test_shot.json" },
        { "Drive1", "res://modules/openfairway/assets/data/driver1.json" },
        { "Drive2", "res://modules/openfairway/assets/data/driver2.json" },
        { "Drive3", "res://modules/openfairway/assets/data/driver3.json" },
        { "Drive4", "res://modules/openfairway/assets/data/driver4.json" },
        { "Wood Low", "res://modules/openfairway/assets/data/wood_low_test_shot.json" },
        { "Wood1", "res://modules/openfairway/assets/data/wood1.json" },
        { "Wood2", "res://modules/openfairway/assets/data/wood2.json" },
        { "Wedge", "res://modules/openfairway/assets/data/wedge_test_shot.json" },
        { "Wedge2", "res://modules/openfairway/assets/data/wedge_test_shot2.json" },
        { "Bump", "res://modules/openfairway/assets/data/bump_test_shot.json" },
        { "Bump & Run", "res://modules/openfairway/assets/data/bump_and_run.json" },
        { "Bump & Run SL", "res://modules/openfairway/assets/data/bump_and_run_slow.json" },
        { "Approach Mid", "res://modules/openfairway/assets/data/approach_mid_iron_test_shot.json" },
        { "Topped", "res://modules/openfairway/assets/data/topped_test_shot.json" },
        { "Checked", "res://modules/openfairway/assets/data/checked_test_shot.json" },
        { "Flop", "res://modules/openfairway/assets/data/flop_test_shot.json" },
        { "Chip", "res://modules/openfairway/assets/data/chip_test_shot.json" },
        { "5iron", "res://modules/openfairway/assets/data/5iron.json" },
    };

    public const string DefaultShot = "res://modules/openfairway/assets/data/drive_test_shot.json";
}
