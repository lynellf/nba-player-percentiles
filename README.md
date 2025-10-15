# Synergy Play Types Exporter (JSON)

Standalone Python script that batches NBA Synergy Play Types data via the `nba_api` library into a nested JSON structure by season, grouping, and play type. Configure seasons, groupings, and play types by editing constants in `app.py`.

## Requirements

- Python 3.8 or higher
- `nba_api`
- `pandas`

Install dependencies:

```bash
pip install nba_api pandas
```

## Configuration

Open `app.py` and edit these constants:

```python
# ===== Configuration Constants =====

# Seasons to iterate over
TIME_FRAMES = ["2020-21", "2024-25"]

# Aggregation mode: Totals or PerGame
PER_MODE = PerModeSimple.per_game

# Fetch for players ("P") or teams ("T")
PLAYER_OR_TEAM = PlayerOrTeamAbbreviation.default

# Season type: Regular, Playoffs, All Star
SEASON_TYPE = SeasonTypeAllStar.default

# Groupings to include
TYPE_GROUPINGS = [TypeGrouping.offensive, TypeGrouping.defensive]

# Play types to include (uses all values in PlayType)
PLAY_TYPES = [...]  # defined automatically in script

# Optional name filters (substring match)
TEAM_NAME_FILTER = None   # e.g. "Lakers"
PLAYER_NAME_FILTER = None # e.g. "Jordan"

# Output JSON file
OUTPUT_FILE = "synergy_play_types.json"
```

Save changes after adjusting values.

## Usage

Run the script:

```bash
python3 app.py
```

On completion, `OUTPUT_FILE` contains a JSON object with this nested structure:

```json
{
  "2020-21": {
    "columns": ["SEASON_ID","TEAM_ID","TEAM_NAME", ...],
    "offensive": {
      "Transition": { "players": [ [...], [...], ... ] },
      "Isolation":  { "players": [ [...], [...], ... ] },
      ...
    },
    "defensive": {
      "Transition": { "players": [ [...], [...], ... ] },
      "Isolation":  { "players": [ [...], [...], ... ] },
      ...
    }
  },
  "2024-25": {
    "columns": [...],
    "offensive": { ... },
    "defensive": { ... }
  }
}
```

- Top-level keys are season strings from `TIME_FRAMES`.
- Each season object has a `"columns"` array (column names).
- Under each grouping (`"offensive"`, `"defensive"`), each play type maps to an object with:
  - `"players"`: an array of rows, where each row is an array of values corresponding to `columns`.

## Example

1. Set:
   ```python
   TIME_FRAMES = ["2022-23"]
   TYPE_GROUPINGS = [TypeGrouping.offensive]
   TEAM_NAME_FILTER = "Lakers"
   ```
2. Run:
   ```bash
   python3 app.py
   ```
3. Inspect `synergy_play_types.json` to find:
   ```json
   {
     "2022-23": {
       "columns": [ ... ],
       "offensive": {
         "Transition": { "players": [ [...], ... ] },
         ...
       }
     }
   }
   ```

## License

MIT License
