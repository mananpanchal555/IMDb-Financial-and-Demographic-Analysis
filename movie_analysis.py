import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('/Users/mananpanchal1/Downloads/Study 2/New files of GITHUB Link /Python IMDB Rating Analysis/Movie Assignment Data.csv')

print("Dataset Shape:", df.shape)
print("---")

# 2. Financial Analysis: Return on Investment (ROI)
# Business Context: Which movies generated the highest percentage return on their production budget?
df['ROI_Percentage'] = ((df['Gross'] - df['budget']) / df['budget']) * 100
top_roi = df.sort_values(by='ROI_Percentage', ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x='ROI_Percentage', y='Title', data=top_roi, palette='viridis')
plt.title('Top 10 Movies by Return on Investment (ROI %)')
plt.xlabel('ROI (%)')
plt.ylabel('Movie Title')
plt.tight_layout()
plt.savefig('roi_analysis.png')
plt.show()

# 3. Market Trends: Primary Genre Distribution
# Business Context: What genres dominate the top 100 highest-rated movies?
plt.figure(figsize=(10, 6))
genre_counts = df['genre_1'].value_counts()
sns.barplot(x=genre_counts.values, y=genre_counts.index, palette='mako')
plt.title('Distribution of Top 100 Movies by Primary Genre')
plt.xlabel('Number of Movies')
plt.ylabel('Primary Genre')
plt.tight_layout()
plt.savefig('genre_distribution.png')
plt.show()

# 4. Talent Acquisition: Most Frequent Actors
# Business Context: Which actors are statistically most likely to appear in a top-rated movie?
all_actors = pd.concat([df['actor_1_name'], df['actor_2_name'], df['actor_3_name']])
actor_counts = all_actors.value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=actor_counts.values, y=actor_counts.index, palette='flare')
plt.title('Most Frequent Actors in Top 100 Rated Movies')
plt.xlabel('Number of Appearances')
plt.ylabel('Actor Name')
plt.tight_layout()
plt.savefig('actor_frequency.png')
plt.show()

# 5. Demographic Sentiment Analysis
# Business Context: Is there a discrepancy between how Male and Female audiences rate these top movies?
avg_male = df['VotesM'].mean()
avg_female = df['VotesF'].mean()

print("\n--- Demographic Rating Insights ---")
print(f"Average IMDB Rating by Males: {avg_male:.2f}/10")
print(f"Average IMDB Rating by Females: {avg_female:.2f}/10")
if avg_female > avg_male:
    print("Insight: Female audiences, on average, rate these top 100 movies slightly higher than male audiences.")
else:
    print("Insight: Male audiences, on average, rate these top 100 movies slightly higher than female audiences.")