import numpy as np
import pandas as pd


def _unique_medal_rows(df: pd.DataFrame) -> pd.DataFrame:
    cols = [
        "Team",
        "NOC",
        "Games",
        "Year",
        "City",
        "Sport",
        "Event",
        "Medal",
    ]
    return df.drop_duplicates(subset=cols).copy()


def fetch_medal_tally(df: pd.DataFrame, year, country: str) -> pd.DataFrame:
    medal_df = _unique_medal_rows(df)

    if year == "Overall" and country == "Overall":
        temp_df = medal_df
        flag = False
    elif year == "Overall" and country != "Overall":
        temp_df = medal_df[medal_df["region"] == country]
        flag = True
    elif year != "Overall" and country == "Overall":
        temp_df = medal_df[medal_df["Year"] == int(year)]
        flag = False
    else:
        temp_df = medal_df[
            (medal_df["Year"] == int(year)) &
            (medal_df["region"] == country)
        ]
        flag = False

    if flag:
        result = (
            temp_df.groupby("Year")[["Gold", "Silver", "Bronze"]]
            .sum()
            .sort_index()
            .reset_index()
        )
    else:
        result = (
            temp_df.groupby("region")[["Gold", "Silver", "Bronze"]]
            .sum()
            .sort_values("Gold", ascending=False)
            .reset_index()
        )

    for col in ["Gold", "Silver", "Bronze"]:
        result[col] = result[col].astype(int)

    result["Total"] = result["Gold"] + result["Silver"] + result["Bronze"]

    return result


def country_year_list(df: pd.DataFrame):
    years = sorted(df["Year"].dropna().unique().astype(int).tolist())
    years = ["Overall"] + years

    countries = np.sort(df["region"].dropna().unique()).tolist()
    countries = ["Overall"] + countries

    return years, countries


def data_over_time(df: pd.DataFrame, col: str) -> pd.DataFrame:
    result = (
        df.drop_duplicates(["Year", col])
        .groupby("Year")[col]
        .nunique()
        .reset_index(name=col)
        .rename(columns={"Year": "Edition"})
        .sort_values("Edition")
    )

    return result


def most_successful(df: pd.DataFrame, sport: str) -> pd.DataFrame:
    temp_df = df.dropna(subset=["Medal"]).copy()

    if sport != "Overall":
        temp_df = temp_df[temp_df["Sport"] == sport]

    medal_counts = (
        temp_df.groupby("Name")
        .size()
        .reset_index(name="Medals")
        .sort_values("Medals", ascending=False)
        .head(15)
    )

    details = (
        df[["Name", "Sport", "region"]]
        .drop_duplicates("Name")
    )

    result = medal_counts.merge(details, on="Name", how="left")
    return result[["Name", "Medals", "Sport", "region"]]


def yearwise_medal_tally(df: pd.DataFrame, country: str) -> pd.DataFrame:
    temp_df = df.dropna(subset=["Medal"]).copy()
    temp_df = _unique_medal_rows(temp_df)
    temp_df = temp_df[temp_df["region"] == country]

    return (
        temp_df.groupby("Year")
        .size()
        .reset_index(name="Medal")
        .sort_values("Year")
    )


def country_event_heatmap(df: pd.DataFrame, country: str) -> pd.DataFrame:
    temp_df = df.dropna(subset=["Medal"]).copy()
    temp_df = _unique_medal_rows(temp_df)
    temp_df = temp_df[temp_df["region"] == country]

    return (
        temp_df.pivot_table(
            index="Sport",
            columns="Year",
            values="Medal",
            aggfunc="count",
            fill_value=0,
        )
    )


def most_successful_countrywise(
    df: pd.DataFrame, country: str
) -> pd.DataFrame:
    temp_df = df.dropna(subset=["Medal"]).copy()
    temp_df = temp_df[temp_df["region"] == country]

    medal_counts = (
        temp_df.groupby("Name")
        .size()
        .reset_index(name="Medals")
        .sort_values("Medals", ascending=False)
        .head(10)
    )

    details = (
        df[["Name", "Sport"]]
        .drop_duplicates("Name")
    )

    result = medal_counts.merge(details, on="Name", how="left")
    return result[["Name", "Medals", "Sport"]]


def weight_v_height(df: pd.DataFrame, sport: str) -> pd.DataFrame:
    athlete_df = (
        df.drop_duplicates(subset=["Name", "region"])
        .copy()
    )

    athlete_df["Medal"] = athlete_df["Medal"].fillna("No Medal")

    if sport != "Overall":
        athlete_df = athlete_df[athlete_df["Sport"] == sport]

    return athlete_df


def men_vs_women(df: pd.DataFrame) -> pd.DataFrame:
    athlete_df = df.drop_duplicates(subset=["Name", "region"]).copy()

    men = (
        athlete_df[athlete_df["Sex"] == "M"]
        .groupby("Year")["Name"]
        .nunique()
        .reset_index(name="Male")
    )

    women = (
        athlete_df[athlete_df["Sex"] == "F"]
        .groupby("Year")["Name"]
        .nunique()
        .reset_index(name="Female")
    )

    result = men.merge(women, on="Year", how="outer").fillna(0)
    result[["Male", "Female"]] = result[["Male", "Female"]].astype(int)

    return result.sort_values("Year")
