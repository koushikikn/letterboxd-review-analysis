# Do letterboxd one-liners outperform longer reviews?
*p.s. i love movies*

## TLDR
No significant difference in likes between one-liners and long paragraph reviews. However, one-liners account for about 48% of top surfacing reviews, which creates the illusion that witty jokes perform better per post.
In fact, reviews in the medium (<= 150>) range seem to rank most liked of all.

## RESULTS
RESULTS BY REVIEW LENGTH
group            review count  median    mean                    
one-liner(1-15)     40941     0.727794   0.914266
short(16-50)        26443     0.737705   0.948590
medium(51 - 150)    17919     0.763126   0.978961
paragraph(>=150)      242     0.721519   0.952586

P-value (one-liner vs paragraph): 0.37127 

(meaning one liners and para reviews get nearly the same engagement per review)
*(meaning i can continue w my super funny and witty and niche one liners)*

![Median Relative Likes by Review Length](letterboxd-bar.png)

## LIMITATIONS
- **Survivorship / Selection Bias:** The dataset used here (pkchwy/letterboxd-all-movie-data) stores up to 10 popular reviews per movie rather than all, so this measures engagement among already famous reviews.
- **Unobserved factors:** Reviewer follow counts and time elapsed since the movie came out weren't available in this dataset.

