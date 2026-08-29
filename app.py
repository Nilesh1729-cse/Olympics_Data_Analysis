import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns

import helper
import preprocessor


st.set_page_config(
    page_title="Olympics Analysis",
    page_icon="🏅",
    layout="wide",
)


@st.cache_data
def load_data():
    df = pd.read_csv("data/athlete_events.csv")
    region_df = pd.read_csv("data/noc_regions.csv")
    return preprocessor.preprocess(df, region_df)


df = load_data()

st.sidebar.title("🏅 Olympics Analysis")

menu = st.sidebar.radio(
    "Select an option",
    [
        "Medal Tally",
        "Overall Analysis",
        "Country-wise Analysis",
        "Athlete-wise Analysis",
    ],
)


# ============================================================
# 1. MEDAL TALLY
# ============================================================

if menu == "Medal Tally":
    st.title("Medal Tally")

    years, countries = helper.country_year_list(df)

    selected_year = st.sidebar.selectbox(
        "Select Year",
        years,
    )

    selected_country = str(st.sidebar.selectbox(
        "Select Country",
        countries,
    ))

    medal_tally = helper.fetch_medal_tally(
        df,
        selected_year,
        selected_country,
    )

    if selected_year == "Overall" and selected_country == "Overall":
        st.header("Overall Medal Tally")

    elif selected_year != "Overall" and selected_country == "Overall":
        st.header(f"Medal Tally in {selected_year} Olympics")

    elif selected_year == "Overall" and selected_country != "Overall":
        st.header(f"{selected_country} Overall Performance")

    else:
        st.header(
            f"{selected_country} Performance in {selected_year} Olympics"
        )

    st.dataframe(
        medal_tally,
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# 2. OVERALL ANALYSIS
# ============================================================

elif menu == "Overall Analysis":
    st.title("Overall Analysis")

    editions = df["Year"].nunique()
    cities = df["City"].nunique()
    sports = df["Sport"].nunique()
    events = df["Event"].nunique()
    athletes = df["Name"].nunique()
    nations = df["region"].nunique()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Editions", editions)

    with c2:
        st.metric("Hosts", cities)

    with c3:
        st.metric("Sports", sports)

    c4, c5, c6 = st.columns(3)

    with c4:
        st.metric("Events", events)

    with c5:
        st.metric("Nations", nations)

    with c6:
        st.metric("Athletes", athletes)

    # Participating nations over time
    nations_over_time = helper.data_over_time(df, "region")

    fig = px.line(
        nations_over_time,
        x="Edition",
        y="region",
        markers=True,
        title="Participating Nations Over the Years",
    )

    st.plotly_chart(fig, use_container_width=True)

    # Events over time
    events_over_time = helper.data_over_time(df, "Event")

    fig = px.line(
        events_over_time,
        x="Edition",
        y="Event",
        markers=True,
        title="Events Over the Years",
    )

    st.plotly_chart(fig, use_container_width=True)

    # Athletes over time
    athletes_over_time = helper.data_over_time(df, "Name")

    fig = px.line(
        athletes_over_time,
        x="Edition",
        y="Name",
        markers=True,
        title="Athletes Over the Years",
    )

    st.plotly_chart(fig, use_container_width=True)

    # Events by sport and year
    st.subheader("Number of Events Over Time by Sport")

    event_df = df.drop_duplicates(
        ["Year", "Sport", "Event"]
    )

    pivot = (
        event_df.pivot_table(
            index="Sport",
            columns="Year",
            values="Event",
            aggfunc="count",
            fill_value=0,
        )
        .astype(int)
    )

    fig, ax = plt.subplots(figsize=(18, 14))
    sns.heatmap(pivot, annot=True, fmt="d", ax=ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Sport")
    st.pyplot(fig)
    plt.close(fig)

    # Most successful athletes
    st.subheader("Most Successful Athletes")

    sport_list = sorted(df["Sport"].dropna().unique().tolist())
    sport_list.insert(0, "Overall")

    selected_sport = str(st.selectbox(
        "Select a Sport",
        sport_list,
    ))

    successful = helper.most_successful(
        df,
        selected_sport,
    )

    st.dataframe(
        successful,
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# 3. COUNTRY-WISE ANALYSIS
# ============================================================

elif menu == "Country-wise Analysis":
    st.title("Country-wise Analysis")

    country_list = sorted(
        df["region"].dropna().unique().tolist()
    )

    selected_country = str(st.sidebar.selectbox(
        "Select a Country",
        country_list,
    ))

    # Medal tally over years
    country_df = helper.yearwise_medal_tally(
        df,
        selected_country,
    )

    fig = px.line(
        country_df,
        x="Year",
        y="Medal",
        markers=True,
        title=f"{selected_country} Medal Tally Over the Years",
    )

    st.plotly_chart(fig, use_container_width=True)

    # Sports heatmap
    st.subheader(
        f"{selected_country} Excels in the Following Sports"
    )

    heatmap_df = helper.country_event_heatmap(
        df,
        selected_country,
    )

    fig, ax = plt.subplots(figsize=(18, 12))
    sns.heatmap(
        heatmap_df,
        annot=True,
        fmt=".0f",
        ax=ax,
    )

    ax.set_xlabel("Year")
    ax.set_ylabel("Sport")

    st.pyplot(fig)
    plt.close(fig)

    # Top athletes
    st.subheader(
        f"Top 10 Athletes of {selected_country}"
    )

    top10 = helper.most_successful_countrywise(
        df,
        selected_country,
    )

    st.dataframe(
        top10,
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# 4. ATHLETE-WISE ANALYSIS
# ============================================================

elif menu == "Athlete-wise Analysis":
    st.title("Athlete-wise Analysis")

    athlete_df = df.drop_duplicates(
        subset=["Name", "region"]
    ).copy()

    # Age distribution
    age_all = athlete_df["Age"].dropna()

    age_gold = athlete_df.loc[
        athlete_df["Medal"] == "Gold",
        "Age",
    ].dropna()

    age_silver = athlete_df.loc[
        athlete_df["Medal"] == "Silver",
        "Age",
    ].dropna()

    age_bronze = athlete_df.loc[
        athlete_df["Medal"] == "Bronze",
        "Age",
    ].dropna()

    age_fig, age_ax = plt.subplots(figsize=(12, 6))

    sns.kdeplot(age_all, ax=age_ax, label="Overall Age")
    sns.kdeplot(age_gold, ax=age_ax, label="Gold Medalist")
    sns.kdeplot(age_silver, ax=age_ax, label="Silver Medalist")
    sns.kdeplot(age_bronze, ax=age_ax, label="Bronze Medalist")

    age_ax.set_title("Distribution of Age")
    age_ax.set_xlabel("Age")
    age_ax.set_ylabel("Density")
    age_ax.legend()

    st.pyplot(age_fig)
    plt.close(age_fig)

    # Gold medalist age distribution for sports
    st.subheader(
        "Distribution of Age for Gold Medalists by Sport"
    )

    famous_sports = [
        "Basketball",
        "Judo",
        "Football",
        "Tug-Of-War",
        "Athletics",
        "Swimming",
        "Badminton",
        "Sailing",
        "Gymnastics",
        "Art Competitions",
        "Handball",
        "Weightlifting",
        "Wrestling",
        "Water Polo",
        "Hockey",
        "Rowing",
        "Fencing",
        "Shooting",
        "Boxing",
        "Taekwondo",
        "Cycling",
        "Diving",
        "Canoeing",
        "Tennis",
        "Golf",
        "Softball",
        "Archery",
        "Volleyball",
        "Synchronized Swimming",
        "Table Tennis",
        "Baseball",
        "Rhythmic Gymnastics",
        "Rugby Sevens",
        "Beach Volleyball",
        "Triathlon",
        "Rugby",
        "Polo",
        "Ice Hockey",
    ]

    distributions = []
    labels = []

    for sport in famous_sports:
        temp_df = athlete_df[
            athlete_df["Sport"] == sport
        ]

        gold_ages = temp_df.loc[
            temp_df["Medal"] == "Gold",
            "Age",
        ].dropna()

        if not gold_ages.empty:
            distributions.append(gold_ages)
            labels.append(sport)

    if distributions:
        sport_age_fig, sport_age_ax = plt.subplots(figsize=(14, 8))

        for ages, label in zip(distributions, labels):
            sns.kdeplot(
                ages,
                ax=sport_age_ax,
                label=label
            )

        sport_age_ax.set_title(
            "Distribution of Age for Gold Medalists by Sport"
        )
        sport_age_ax.set_xlabel("Age")
        sport_age_ax.set_ylabel("Density")
        sport_age_ax.legend(
            bbox_to_anchor=(1.02, 1),
            loc="upper left"
        )

        st.pyplot(sport_age_fig)
        plt.close(sport_age_fig)

    # Height vs weight
    st.subheader("Height vs Weight")

    sport_list = sorted(
        df["Sport"].dropna().unique().tolist()
    )
    sport_list.insert(0, "Overall")

    selected_sport = str(st.selectbox(
        "Select a Sport for Height vs Weight",
        sport_list,
        key="height_weight_sport",
    ))

    temp_df = helper.weight_v_height(
        df,
        selected_sport,
    )

    temp_df = temp_df.dropna(
        subset=["Height", "Weight", "Sex", "Medal"]
    )

    fig, ax = plt.subplots(figsize=(10, 7))

    sns.scatterplot(
        data=temp_df,
        x="Weight",
        y="Height",
        hue="Medal",
        style="Sex",
        s=60,
        ax=ax,
    )

    ax.set_title(
        f"Height vs Weight - {selected_sport}"
    )

    st.pyplot(fig)
    plt.close(fig)

    # Men vs women participation
    st.subheader("Men vs Women Participation Over the Years")

    participation = helper.men_vs_women(df)

    fig = px.line(
        participation,
        x="Year",
        y=["Male", "Female"],
        markers=True,
        title="Male vs Female Participation",
    )

    fig.update_layout(
        height=600,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )
