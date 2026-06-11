import pandas as pd
from statsbombpy import sb


def fetch_local_tournament_data():
    """
    Directly pulls World Cup performance data structures into local DataFrames.
    Operates identically to yfinance's financial data extraction model.
    """
    print("🔄 Connecting to open-source sports data repository...")

    # 1. View all freely available competitions to find the World Cup ID
    # This acts like searching a financial ticker directory
    all_competitions = sb.competitions()

    # Filter the list down locally to show only the FIFA World Cup entries
    world_cup_directory = all_competitions[all_competitions['competition_name'] == 'FIFA World Cup']

    print("\n📦 Available Free World Cup Datasets:")
    print(world_cup_directory[['competition_id', 'season_id', 'season_name']])

    # 2. Extract matches from a target tournament season (e.g., Season ID 90 = 2022 World Cup)
    # This single call downloads the entire fixture table instantly
    print("\n📥 Pulling match metrics data straight to local memory...")
    # Change this line in your fetch_local_tournament_data() function:
    wc_matches = sb.matches(competition_id=43, season_id=106)

    # 3. Clean up and select raw data variables for your Poisson/Predictor models
    # We strip out event granularities to keep a structured performance profile
    predictive_columns = [
        'match_id', 'match_date', 'kick_off',
        'home_team', 'away_team',
        'home_score', 'away_score',
        'match_status'
    ]
    cleaned_fixtures = wc_matches[predictive_columns]

    # 4. Save locally to your computer as data files
    csv_out = "local_world_cup_matrix.csv"
    excel_out = "local_world_cup_matrix.xlsx"

    cleaned_fixtures.to_csv(csv_out, index=False)
    cleaned_fixtures.to_excel(excel_out, index=False)

    print(f"\n✅ Local download complete! Dataframes compiled successfully.")
    print(f"📁 Raw CSV Matrix: {csv_out}")
    print(f"📁 Excel Data Sheet: {excel_out}")

    # Display the first few match profiles
    print("\n--- Local Dataset Sample Preview ---")
    print(cleaned_fixtures.head(3).to_string())

    return cleaned_fixtures


if __name__ == "__main__":
    fetch_local_tournament_data()

