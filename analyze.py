import pandas as pd 
import matplotlib.pyplot as plt 
from scipy.stats import mannwhitneyu

#load data & count the words
df = pd.read_csv("letterboxd_reviews_sample.csv")
df = df.dropna(subset=["movie", "review_text", "likes"])
df["word_count"] = df["review_text"].astype(str).str.split().str.len()
df = df[df["word_count"] > 0]

#categorize reviews into 4
def get_length_group(words):
    if words <= 15:
        return "one-liner" #op does this alot
    elif words <= 50:
        return "short"
    elif words <= 150:
        return "medium"
    else:
        return "paragraph" #respect frl

df["group"] = df["word_count"].apply(get_length_group)

#compare likes to movie's avg to control as per popularity
movie_avg = df.groupby("movie")["likes"].transform("mean")
df["relative_likes"] = df["likes"] / (movie_avg + 1)

#print results table
order = ["one-liner", "short", "medium", "paragraph"]
summary = df.groupby("group")["relative_likes"].agg(["count", "median", "mean"]).loc[order]
print("\n RESULTS BY REVIEW LENGTH")

print(summary)

#check if diff between one liner & para reviews are statistically real
#difference as in, how they're each received by the wider letterboxd user base
oneliners = df[df["group"] == "one-liner"]["relative_likes"]
paragraphs = df[df["group"] == "paragraph"]["relative_likes"]
stat, p_value = mannwhitneyu(oneliners, paragraphs)
print("P-value (one-liner vs paragraph):", round(p_value, 5))

#bar chart of median relative likes
plt.figure(figsize=(7, 4))
plt.bar(summary.index, summary["median"], color="skyblue")
plt.title("Median relative likes by review length")
plt.xlabel("Review Length Group")
plt.ylabel("Relative likes (vs movie avg)")
plt.tight_layout()
plt.savefig("letterboxd-bar.png")
print("\nSaved letterboxd-bar.png")