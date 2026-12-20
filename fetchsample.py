import pandas as pd 
from datasets import load_dataset
ds = load_dataset("pkchwy/letterboxd-all-movie-data", split="train", streaming=True)

flat_rows = []
for movie in ds.take(10_000):
    for r in movie.get("reviews") or []:
        text = r.get("review_text")
        likes = r.get("likes")
        if text and likes is not None:
            try:
              flat_rows.append({
                "movie": movie.get("title"),
                "genres": str(movie.get("genres")),
                "movie_rating": movie.get("rating"),
                "username": r.get("username"),
                "review_text": text.strip(),
                "likes": int(str(likes).replace(",", ""))              
              })
            except ValueError:
                continue
df = pd.DataFrame(flat_rows)
df.to_csv("letterboxd_reviews_sample.csv", index=False)
print(f"saved {len(df)} to your csv file")