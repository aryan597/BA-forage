import pandas as pd
import sys
from pathlib import Path


def load_flight_data(file_path: str) -> pd.DataFrame:
    """Load flight schedule from Excel file."""
    df = pd.read_excel(file_path)
    
    column_mapping = {
        "ARRIVAL_REGION": "Region",
        "AIRCRAFT_TYPE": "Aircraft_Type",
        "HAUL": "Haul",
        "TIER1_ELIGIBLE_PAX": "Tier_1_Pax",
        "TIER2_ELIGIBLE_PAX": "Tier_2_Pax",
        "TIER3_ELIGIBLE_PAX": "Tier_3_Pax",
        "ARRIVAL_STATION_CD": "Destination"
    }
    df = df.rename(columns=column_mapping)
    
    return df


def create_grouping_key(df: pd.DataFrame) -> pd.DataFrame:
    """Create grouping key from Haul, Region, and Aircraft_Type."""
    df = df.copy()
    df["Grouping"] = (
        df["Haul"].astype(str) + " – " + 
        df["Region"].astype(str) + " – " + 
        df["Aircraft_Type"].astype(str)
    )
    return df


def aggregate_passengers(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate passenger counts by grouping key."""
    grouped = df.groupby("Grouping").agg({
        "Destination": lambda x: ", ".join(sorted(x.unique()[:4])),
        "Tier_1_Pax": "sum",
        "Tier_2_Pax": "sum",
        "Tier_3_Pax": "sum"
    })
    
    grouped["Total_Pax"] = (
        grouped["Tier_1_Pax"] + 
        grouped["Tier_2_Pax"] + 
        grouped["Tier_3_Pax"]
    )
    
    grouped["Tier 1 %"] = (grouped["Tier_1_Pax"] / grouped["Total_Pax"] * 100).round(2)
    grouped["Tier 2 %"] = (grouped["Tier_2_Pax"] / grouped["Total_Pax"] * 100).round(2)
    grouped["Tier 3 %"] = (grouped["Tier_3_Pax"] / grouped["Total_Pax"] * 100).round(2)
    
    return grouped


def create_lookup_table(grouped: pd.DataFrame, df: pd.DataFrame) -> pd.DataFrame:
    """Create final lounge eligibility lookup table."""
    examples = (
        df.groupby("Grouping")["Destination"]
          .apply(lambda x: ", ".join(sorted(x.unique()[:4])))
    )
    
    final = pd.DataFrame({
        "Grouping": grouped.index,
        "Example Destinations": examples,
        "Tier 1 %": grouped["Tier 1 %"],
        "Tier 2 %": grouped["Tier 2 %"],
        "Tier 3 %": grouped["Tier 3 %"],
        "Notes": ""
    })
    
    return final


def main():
    """Main function to process flight data and create lookup table."""
    script_dir = Path(__file__).parent
    input_file = script_dir / "flight_schedule.xlsx"
    output_file = script_dir / "lounge_eligibility_lookup.xlsx"
    
    if not input_file.exists():
        print(f"Error: Input file not found: {input_file}")
        sys.exit(1)
    
    print(f"Loading flight data from {input_file}...")
    df = load_flight_data(str(input_file))
    
    print("Creating grouping key...")
    df = create_grouping_key(df)
    
    print("Aggregating passenger data...")
    grouped = aggregate_passengers(df)
    
    print("Creating lookup table...")
    final = create_lookup_table(grouped, df)
    
    final.to_excel(output_file, index=False)
    print(f"Saved: {output_file}")
    print("\nLookup Table Preview:")
    print(final.to_string())


if __name__ == "__main__":
    main()
