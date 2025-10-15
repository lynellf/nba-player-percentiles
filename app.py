#!/usr/bin/env python3
"""
Batch export of Synergy Play Types data to nested JSON by season, grouping, and play type.
Adjust the constants below to control which seasons, groupings, and play types to fetch.
"""

import sys
import json
import time

try:
    import pandas as pd
except ImportError:
    sys.exit("Please install pandas: pip install pandas")

from nba_api.stats.endpoints import SynergyPlayTypes
from nba_api.stats.library.parameters import (
    LeagueID,
    PerModeSimple,
    PlayerOrTeamAbbreviation,
    SeasonTypeAllStar,
    Season,
    PlayType,
    TypeGrouping,
)

# ===== Configuration Constants =====

# Seasons to iterate over (e.g. ["2020-21", "2024-25"])
TIME_FRAMES = ["2020-21", "2021-2022", "2022-2023", "2023-2024", "2024-25"]

# Aggregation mode (Totals or PerGame)
PER_MODE = PerModeSimple.per_game

# Fetch context: "P" for player, "T" for team
PLAYER_OR_TEAM = PlayerOrTeamAbbreviation.player

# Season type (Regular Season, Playoffs, All Star)
SEASON_TYPE = SeasonTypeAllStar.default

# Which type groupings to include
TYPE_GROUPINGS = [
    TypeGrouping.offensive,
    TypeGrouping.defensive,
]

# All available play types
PLAY_TYPES = [
    value
    for key, value in vars(PlayType).items()
    if not key.startswith("_") and isinstance(value, str)
]

# NBA league
LEAGUE_ID = LeagueID.nba

# Optional team/player name filter substring
TEAM_NAME_FILTER = "Detroit Pistons"   # e.g. "Lakers"
PLAYER_NAME_FILTER = None # e.g. "Jordan"

# Output JSON file
OUTPUT_FILE = "synergy_play_types_det_2021-2025.json"


def fetch_dataset(season, grouping, play_type):
    """Instantiate endpoint and return the DataFrame."""
    spt = SynergyPlayTypes(
        league_id=LEAGUE_ID,
        per_mode_simple=PER_MODE,
        player_or_team_abbreviation=PLAYER_OR_TEAM,
        season_type_all_star=SEASON_TYPE,
        season=season,
        play_type_nullable=play_type,
        type_grouping_nullable=grouping,
    )
    try:
        df = spt.get_data_frames()[0]
    except Exception:
        df = spt.synergy_play_type.get_data_frame()
    # apply optional name filters
    if TEAM_NAME_FILTER and "TEAM_NAME" in df.columns:
        df = df[df["TEAM_NAME"].str.contains(TEAM_NAME_FILTER, case=False, na=False)]
    if PLAYER_NAME_FILTER and "PLAYER_NAME" in df.columns:
        df = df[df["PLAYER_NAME"].str.contains(PLAYER_NAME_FILTER, case=False, na=False)]
    return df


def main():
    result = {}
    for season in TIME_FRAMES:
        result[season] = {}
        season_columns = None

        for grouping in TYPE_GROUPINGS:
            result[season].setdefault(grouping, {})
            for play_type in PLAY_TYPES:
                df = fetch_dataset(season, grouping, play_type)
                time.sleep(1)
                # initialize columns list once per season
                if season_columns is None:
                    season_columns = df.columns.tolist()
                    result[season]["columns"] = season_columns
                # store rows as list of lists
                result[season][grouping][play_type] = {
                    "players": df.values.tolist()
                }

    # write nested JSON
    with open(OUTPUT_FILE, "w") as f:
        json.dump(result, f, indent=2)

    print(f"Saved nested JSON to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
