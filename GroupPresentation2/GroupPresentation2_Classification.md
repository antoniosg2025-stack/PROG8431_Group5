# PROG8431 Group 5 | Seven-minute run sheet

Use the executed `GroupPresentation2_Classification.ipynb` as the presentation. Keep this run sheet open separately as speaker notes. The end times are the handoffs.

| Time | Speaker | Notebook | What to show and say |
|---|---|---|---|
| 0:00–0:25 | Antonio | A | Introduce Group 5 and ask whether location and community characteristics can identify above-median Ontario listings. |
| 0:25–1:05 | Antonio | B–C | Name the three data sources and point out the cleaning, joins and prepared predictors. |
| 1:05–1:30 | Antonio | C | Explain why listing price is excluded from the predictors and show that both models use the shared evaluator and 0.5 cutoff. Hand off to Asangika. |
| 1:30–2:10 | Asangika | D | Show the $384,900 median cutoff. Explain class 1 and class 0 and point out the near-even class balance. |
| 2:10–2:55 | Asangika | E | Show the stratified 80/20 split and the class-share and predictor-mean checks. Explain why the team evaluates on held-out rows. |
| 2:55–4:00 | Asangika | F | Show Logistic Regression’s train and test confusion matrices. Explain the scaling pipeline and give one example of how to read a coefficient. Hand off to Ved. |
| 4:00–4:25 | Ved | G | Explain Gaussian Naïve Bayes, its assumptions and the shared training set and cutoff. |
| 4:25–4:55 | Ved | G | Show both Naïve Bayes confusion matrices. On the test matrix, point to the 1,390 correctly identified high-price listings, 949 misses and 655 false alarms. |
| 4:55–5:30 | Ved | H | Explain F1, compare the test scores and show the trade-off in the error table. Hand off to Antonio. |
| 5:30–6:20 | Antonio | I | State the team’s model choice and explain when fewer false alarms could matter more than catching more expensive listings. |
| 6:20–7:00 | Antonio | J | Summarize what the results say about the research question and give the limitations the team documented. Finish at 7:00. |

## Ved’s speaking notes

**4:00–4:25 · Section G.** “I trained Gaussian Naïve Bayes on the same rows and predictors as Logistic Regression. It uses a bell-shaped distribution for each predictor within each price class. It assumes predictors are independent within each class, which is a simplification because some of our census measures are related. We use the same cutoff for both models.”

**4:25–4:55 · Section G.** “In these matrices, the rows are the actual classes, and the columns are the predictions. On the test set, Naïve Bayes correctly identified 1,390 high-price listings. It missed 949 and raised 655 false alarms. In the training matrix, the same squares show how it performed on the rows it learned from.”

**4:55–5:30 · Section H.** “We added F1 because it combines how often a high-price flag was correct and how many high-price listings we found. On the test set, Logistic Regression had about 68.5% accuracy and an F1 of 0.686. Naïve Bayes had 65.8% accuracy and an F1 of 0.634. Naïve Bayes raised 92 fewer false alarms but missed 221 more high-price listings. Antonio will explain how that trade-off affects our model choice.”

## Ved’s quick answers

- **What is balanced accuracy?** The average of the two class recall scores. Each class has the same weight.
- **Why use the test set?** It estimates performance on listings the models did not train on.
- **What does Gaussian mean?** The model uses a normal distribution for each predictor within each class.
- **How much did accuracy change from train to test?** Logistic Regression went from 68.47% to 68.51%. Naïve Bayes went from 65.85% to 65.76%.
- **How would you change the cutoff live?** Pass a different `threshold` to `evaluate_classifier`. Apply the same cutoff to both models for the comparison, and use training or validation data to choose a cutoff before reporting final test results.
