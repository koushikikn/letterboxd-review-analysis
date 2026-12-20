# Do letterboxd one-liners outperform longer reviews?
*p.s. i love movies*

## TL;DR
No significant difference in likes between one-liners and long paragraph reviews. However, one-liners account for about 48% of top surfacing reviews, which creates the illusion that witty jokes perform better per post.
In fact, reviews in the medium (51 - 150) range seem to rank most liked of all.

## WHY THIS PROJECT?
As a letterboxd one liner reviewer, it's always irked me when i see online forums diss such reviews. While I get that one liners can often seem too cryptic to properly describe the movie, this sort of humour creates a sense of approachability & camaraderie that social media is for. Similarly, longer reviews provide a deep analysis into the plot and pacing of a movie, which are just as crucial to the film space. 
I ran this study to see what the consensus amongst the Letterboxd user base is.

## RESULTS

*NOTE: Likes were normalized relative to each movie's average review so blockbusters wouldn't skew the data.*
| Group | Review Count | Median Relative Likes | Mean Relative Likes |
| :--- | :---: | :---: | :---: |
| **one-liner** (`1–15`) | 40,941 | 0.727794 | 0.914266 |
| **short** (`16–50`) | 26,443 | 0.737705 | 0.948590 |
| **medium** (`51–150`) | 17,919 | 0.763126 | 0.978961 |
| **paragraph** (`151+`) | 242 | 0.721519 | 0.952586 |


P-value (one-liner vs paragraph): 0.37127 

(meaning one liners and para reviews get nearly the same engagement per review)

*(meaning i can continue w my super funny and witty and niche one liners)*

![Median Relative Likes by Review Length](letterboxd-bar.png)

The visual flatness in the chart confirms that both the reviews are rewarded almost the same.

## LIMITATIONS
- **Survivorship / Selection Bias:** The dataset used here (pkchwy/letterboxd-all-movie-data) stores up to 10 popular reviews per movie rather than all, so this measures engagement among already famous reviews. 
- **Unobserved factors:** Reviewer follow counts and time elapsed since the movie came out weren't available in this dataset.

