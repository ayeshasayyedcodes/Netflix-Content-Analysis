import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("netflix_titles.xlsx")

print("Dataset Shape:", df.shape)
print(df.head())

# Remove unknown countries
df = df.dropna(subset=["country"])
df = df[df["country"] != "Not Given"]

# Separate multiple countries
df["country"] = df["country"].str.split(",")

# Create separate rows for each country
df = df.explode("country")

# Remove extra spaces
df["country"] = df["country"].str.strip()

print(df["country"].head(10))

country_count = df.groupby("country")["show_id"].count()

country_count = country_count.sort_values(ascending=False)

print("\nContent Count by Country:")
print(country_count)

top_countries = country_count.head(10)

print("\nTop 10 Content-Producing Countries:")
print(top_countries)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_countries.values,
    y=top_countries.index,
    hue=top_countries.index,
    palette="viridis",
    legend=False
)

plt.title("Top 10 Netflix Content-Producing Countries")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()

# Save BEFORE displaying
plt.savefig("screenshots/country_ranking.png", dpi=300, bbox_inches="tight")

plt.show()
plt.close()



plt.figure(figsize=(9, 9))

plt.pie(
    top_countries.values,
    labels=top_countries.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Content Distribution - Top 10 Countries")
plt.tight_layout()

plt.savefig("screenshots/country_distribution.png", dpi=300, bbox_inches="tight")

plt.show()
plt.close()

country_type = pd.crosstab(
    df["country"],
    df["type"]
)

country_type.loc[top_countries.index].plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Movies vs TV Shows by Country")
plt.xlabel("Country")
plt.ylabel("Content Count")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("screenshots/movies_vs_tvshows.png", dpi=300, bbox_inches="tight")

plt.show()
plt.close()

print("\nBusiness Insights:")

print("Top Country:", country_count.index[0])

print("Top Country Content Count:",
      country_count.iloc[0])

print("Total Countries:", country_count.size)

print("Second Highest Country:", country_count.index[1])

print("Lowest Ranked Country:", country_count.index[-1])

country_count.to_csv("country_ranking.csv")

print("\nCountry ranking report saved successfully.")