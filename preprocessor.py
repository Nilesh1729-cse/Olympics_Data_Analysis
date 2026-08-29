import pandas as pd


def preprocess(df: pd.DataFrame, region_df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    region_df = region_df.copy()

    # Keep only Summer Olympics, as in the original project.
    df = df[df["Season"] == "Summer"].copy()

    # Remove conflicting "notes" column if it exists in the region file.
    # The NOC -> region mapping is joined using NOC.
    df = df.merge(region_df[["NOC", "region"]], on="NOC", how="left")

    # Remove exact duplicate rows.
    df = df.drop_duplicates().reset_index(drop=True)

    # Create medal indicator columns.
    medal_dummies = pd.get_dummies(df["Medal"], dtype=int)
    for medal in ["Gold", "Silver", "Bronze"]:
        if medal not in medal_dummies.columns:
            medal_dummies[medal] = 0

    df = pd.concat([df, medal_dummies[["Gold", "Silver", "Bronze"]]], axis=1)

    return df
