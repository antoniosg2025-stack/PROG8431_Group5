# PROG8431 Group 5 | Seven-minute run sheet

Use the executed `GroupPresentation2_Classification.ipynb` as the presentation. Keep this run sheet open separately as speaker notes. The end times are the handoffs.

| Time | Speaker | Notebook | What to show and say |
|---|---|---|---|
| 0:00–0:25 | Antonio | A | Introduce Group 5 and ask whether location and community characteristics can identify above-median Ontario listings. |
| 0:25–1:00 | Antonio | B–C | Name the three data sources and point out the cleaning, joins and prepared predictors. Explain why listing price is excluded from the predictors and that both models use the shared evaluator and 0.5 cutoff. |
| 1:00–1:30 | Antonio | D | Show the $384,900 median cutoff, class 1 and class 0, and the near-even class balance. |
| 1:30–2:10 | Antonio | E | Show the stratified 80/20 split and the class-share and predictor-mean checks. Explain why we evaluate on held-out rows. |
| 2:10–3:30 | Antonio | F | Show Logistic Regression's train and test confusion matrices (68.3% and 68.5% accuracy). Explain the scaling pipeline, read the median dwelling value coefficient, and warn that the demographic coefficients are unreliable because the census predictors overlap. Hand off to Ved. |
| 3:30–4:00 | Ved | G | Explain Gaussian Naïve Bayes, its assumptions and the shared training set and cutoff. |
| 4:00–4:30 | Ved | G | Show both Naïve Bayes confusion matrices. On the test matrix, point to the 1,390 correctly identified high-price listings, 949 misses and 655 false alarms. |
| 4:30–5:15 | Ved | H | Explain F1, compare the test scores and show the trade-off in the error table. Hand off to Antonio. |
| 5:15–6:15 | Antonio | I | State the choice (Logistic Regression), why it wins (correlated predictors break the Naïve Bayes independence assumption) and when Naïve Bayes would be preferred. |
| 6:15–7:00 | Antonio | J | Answer the research question (68.5% vs 50% blind guess) and give the limitations. Finish at 7:00. |

## Ved's speaking notes

**3:30–4:00 · Section G.** "I trained Gaussian Naïve Bayes on the same rows and predictors as Logistic Regression. It uses a bell-shaped distribution for each predictor within each price class. It assumes predictors are independent within each class, which is a simplification because some of our census measures are related. We use the same cutoff for both models."

**4:00–4:30 · Section G.** "In these matrices, the rows are the actual classes, and the columns are the predictions. On the test set, Naïve Bayes correctly identified 1,390 high-price listings. It missed 949 and raised 655 false alarms. In the training matrix, the same squares show how it performed on the rows it learned from."

**4:30–5:15 · Section H.** "We added F1 because it combines how often a high-price flag was correct and how many high-price listings we found. On the test set, Logistic Regression had about 68.5% accuracy and an F1 of 0.686. Naïve Bayes had 65.8% accuracy and an F1 of 0.634. Naïve Bayes raised 92 fewer false alarms but missed 222 more high-price listings. Antonio will explain how that trade-off affects our model choice."

## Quick answers (both speakers)

- **What is balanced accuracy?** The average of the two class recall scores. Each class has the same weight.
- **Why use the test set?** It estimates performance on listings the models did not train on.
- **Why 80/20?** With 23,418 listings, 20% still gives 4,684 test listings, and 80% gives the models the most rows to learn from.
- **What does Gaussian mean?** The model uses a normal distribution for each predictor within each class.
- **How much did accuracy change from train to test?** Logistic Regression went from 68.30% to 68.53%. Naïve Bayes went from 65.86% to 65.76%. Neither model overfits.
- **Why does Logistic Regression win?** Our census predictors are correlated, which breaks the Naïve Bayes independence assumption.
- **How would you change the cutoff live?** Pass a different `threshold` to `evaluate_classifier`. Apply the same cutoff to both models for the comparison, and use training or validation data to choose a cutoff before reporting final test results.
