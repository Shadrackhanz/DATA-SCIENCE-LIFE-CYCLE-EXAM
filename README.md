# PREDICTING-THE-SCHOOL-DROP-OUT-RATE-FOR-STUDENTS-A-MACHINE-LEARNING-MODEL
A school dropout is an individual who after fully enrolling for a course at an institution discontinues their education before course completion and is not enrolled at any other institution.  According to United Nations Educational, Scientific and Cultural Organization, more than 272 million children and youth are school drop outs.
### NULL HYPOTHESES
- There is no statistically significant relationship between household income levels and high school drop our rates.
- Parental level of education has no significant effect on the likelihood of a student dropping out of school.
### ALTERNATIVE HYPOTHESES
- There is a statistically significant relationship between household income levels and high school drop our rates.
- Parental level of education has a significant effect on the likelihood of a student dropping out of school.
### DATA SOURCING
- The dataset was obtained from UC Irvine Machine learning repository. It contains 4424 observations and 37 observations with available code.
- Continuous variables included: Previous qualification (grade), Admission grade, Age at enrollment, Curricular units 1st sem (grade), - -Curricular units 2nd sem (grade), Unemployment rate, Inflation rate, GDP
- Categorical variables included: Marital status, Application mode, Application order, Course, Daytime/evening attendance, Previous qualification, Nationality, Mother's qualification, Father's qualification, Mother's occupation, Father's occupation, Displaced, Educational special needs, Debtor, Tuition fees up to date, Gender, Scholarship holder, International, Target
- Count variables included: Curricular units 1st sem (credited),Curricular units 1st sem (enrolled), Curricular units 1st sem (evaluations), Curricular units 1st sem (approved), Curricular units 1st sem (without evaluations), Curricular units 2nd sem (credited), Curricular units 2nd sem (enrolled), Curricular units 2nd sem (evaluations), Curricular units 2nd sem (approved), Curricular units 2nd sem (without evaluations)
- The outcome  was the target.
- The text data was obtained from google scholar. It contained 550 texts on school dropouts.
### DATA CLEANING
- No missing values were found in the dataset.
- The dataset did not contain any duplicate values.
- The data per column contained appropriate data types.
- Structural/formatting errors were fixed.
### EXPLORATORY DATA ANALYSIS
- It contains 4424 observations and 37 observations
- Majority of the students were single(88%) and 97% were Portuguese.
- Majority of the students attended day time classes (89%).
- 84% had attained secondary education
- The inflation rate, GDP and Unemployment rate were multimodal
- The previous qualification grade was  left skewed.
- Th e distribution of circular units in the first semester was left skewed due to outliers that formed majority of the records in that column.(>700).
- Circular units in semesters one and two had a strong positive correlation(+0.84) however, their VIF were 3.34 and 3.35 consecutively. All other continuous variables had correlation coefficients between -0.1 and +0.07 with VIF less than 3 indicating than multicollinearity was less likely to affect the model.
- For the outcome, the target, majority were graduates(49%), followed by dropouts(32%) and then those enrolled accounted for 17% of the students.
- The average Credited curricular units per semester were much less than those evaluated.
### HYPOTHESIS TESTS
Whether students’ characteristics  and previous performance differ per outcome(target) category.
- For Continuous and Count variables: ANOVA and Kruskal–Wallis tests found the previous qualification, unemployment rate, circular units(1st sem)(grade) and circular units(2nd sem)(grade) to significantly associate with the target since the p values were <0.05.
- For continuous variables, Chi-square tests of independence showed that all categorical variables except the nationality were significantly associated with the target since the p values were less than 0.05.
Skewness, outliers, unequal variances may account for differences in parametric/non parametric test variances. To mitigate this check and correct the above mentioned inconsistencies without entirely depending upon outliers.
### KEY INSIGHTS FOR STAKEHOLDERS
- Only 27% of mothers to the students attained secondary education and accounted for the majority of the mothers.
- Majority  of the fathers to the students (27%) attained basic education.
- Inflation and GDP were multimodal.
- Approximately 32% of the students were school drop outs.
- Majority (89%) of the students attained day time classes.
### STATISTICAL MODELLING
A Baseline majority class model was created before creating a multinomial logistic regression model. The choice of modelling was influenced by;
- The outcome variable ( Target) having three subcategories.
- Previous grades, circular units, inflation rates varied among different outcome variables.
For the outcome, the target, majority were graduates(49%), followed by dropouts(32%) and then those enrolled accounted for 17% of the students.
Interaction term: The interaction between first-semester grade and previous qualification grade is theoretically plausible because the relationship between prior academic preparation and student outcomes may depend on performance during the first semester.
#### Models
- The predictor variables excluded second semester results as we aimed to create an early warning student drop out predictor model. The test size was 0.2 and train size was 0.8 since it produced the best scores per model.
- For the baseline model, the model accuracy was 49.94%. It predicted all students as graduates, which was erratic. The model was only able to correctly identify graduates. It failed to correctly identify those enrolled and those who dropped out. The F1 score was 0.22. 
                precision    recall  f1-score   support
 Dropout       0.00      0.00      0.00       284
 Enrolled       0.00      0.00      0.00       159
 Graduate       0.50      1.00      0.67       442
- For the multinomial regression model, the accuracy was 76.84%, F1 score of 68.26% ( meaning a reasonable balance between precision and recall. For those who actually dropped out of school, the precision was 79 % meaning the model correctly predicted 79% of school drop outs. A recall of 77 % means the model identified 77% of actual drop outs.
                precision    recall  f1-score   support
Dropout       0.75      0.75      0.75       284
Enrolled       0.43      0.18      0.25       159
Graduate       0.76      0.93      0.84       442
- Compared to the hypothesis tests, the model shows outcome subgroup specific coefficients that vary. For example, among unemployed school dropouts, there was no statistical significance with the outcome while for graduates and those enrolled, there was a strong statistical significance with the outcome. 
- An interaction between previous qualification grade and first-semester academic grade was introduced to investigate whether the relationship between students' prior academic preparation and their eventual academic outcomes depended on their first-semester performance. 
- Comparison of the main-effects model and the interaction model showed no change in accuracy (73.79%), balanced accuracy (63.91%) or macro F1-score (64.29%). Test log loss improved marginally from 0.6389 to 0.6386. These findings suggest that incorporating the interaction did not produce a meaningful improvement in predictive performance. A likelihood-ratio test was subsequently used to assess whether the interaction improved statistical model fit.
- In the case of balance, majority were graduates(49%), followed by dropouts(32%) and then those enrolled accounted for 17% of the students.
- For all subgroups of the outcome, the points were close to the diagonal line which indicate good calibration.
- For all models the VIF was between 1 and 5 which is acceptable.
- There were no duplicate records so the  observations were independent.
- Data Leakage and Validation Design
- Since the model was designed to predict students' eventual outcomes at the end of the first semester, all second-semester variables were therefore excluded from the predictor set .The Target variable was excluded , from the independent predictors. 
- The dataset had no duplicate variables.
- Finally, preprocessing leakage was addressed by incorporating numerical scaling and categorical encoding into a preprocessing pipeline. - The transformations were fitted using the training data and subsequently applied to the test data. 
- The dataset was divided into training and testing subsets using an 80:20 random split. The training subset was used to fit the model, while the testing subset was reserved for evaluating its predictive performance on previously unseen observations.
- Stratified sampling was applied during the split to preserve approximately the same proportions of Dropout, Enrolled and Graduate students in both subsets since the dataset was imbalanced. This was important because the outcome classes were imbalanced, with Graduate students representing the largest category and Enrolled students the smallest.
- A random split was considered appropriate because the analysis focused on predicting student outcomes within the available student population rather than forecasting outcomes across a defined chronological sequence. However, a time-based split would be more appropriate if the intended application were to predict outcomes for future admission cohorts.
- Repeated entities did not exist.
#### Sensitivity analysis
The Macro F1 scores are very similar indicating that conclusions are relatively robust to the assumptions tested.
Scenario  Accuracy                        Balanced         Accuracy  Macro F1
0           Reference: tuned model    0.7345             0.6167       0.612
1  Lower regularization strength C    0.7345         0.6167    0.612
2          Without class weighting    0.7345             0.6167        0.612
Using Confidence Intervals of 95%
Macro F1 95% CI: (np.float64(0.6258816340120863), np.float64(0.691127952476251))
Accuracy 95% CI: (np.float64(0.6655367231638418), np.float64(0.727683615819209))
Balanced accuracy 95% CI: (np.float64(0.6312142366435534), np.float64(0.7034088885465776))

Dropout      Enrolled        Graduate
0  0.059236  0.144416  0.796348
1  0.070062  0.181651  0.748286
2  0.299088  0.373676  0.327236
3  0.064528  0.070095  0.865378
4  0.058498  0.090804  0.850697

#### Model evaluation
- The model achieved 69.83% accuracy, a Macro F1-score of 0.6590, and a multiclass ROC-AUC of 0.8514, indicating moderate classification performance and good discriminatory ability.
- It performed best in predicting Graduates (F1 = 0.80), followed by Dropouts (F1 = 0.73).
- Performance was weakest for Enrolled students (F1 = 0.44), indicating difficulty distinguishing this category from the others.
- Overall, the model shows potential for supporting early student interventions but requires further improvement and validation before deployment.
- Multinomial logistic regression is relatively simple, computationally efficient and interpretable; however, several limitations must be acknowledged. The dataset may not capture all factors influencing student outcomes like student wellbeing, motivation, family responsibilities and the model may also be affected by selection bias if the dataset is not representative of the wider student population. 
#### Machine Learning Modelling
- The Random Forest model was selected as the best-performing machine learning model, achieving a test accuracy of 73.11%, balanced accuracy of 67.13%, and Macro F1-score of 67.37%. It outperformed Multinomial Logistic Regression and Decision Tree in overall predictive performance and demonstrated better classification of Enrolled and Graduate students. Feature selection did not improve its performance, suggesting that the full feature set contained useful information. Consequently, the Random Forest model using all features is the preferred candidate for hyperparameter optimization and subsequent evaluation.
Computational cost: Logistic Regression and Decision Tree require fewer computational resources, while Random Forest is more resource-intensive because it builds multiple trees.
Interpretability: Logistic Regression and Decision Tree are easier to interpret, whereas Random Forest is more complex and less transparent.
Scalability: All three models can handle growing datasets, but Random Forest requires more memory and processing power as dataset size and the number of trees increase.
#### Ablation and sensitivity analysis
- The ablation study identified first-semester approved units as the most influential predictor, followed by tuition-payment status and first-semester evaluation participation.
- This indicates that academic progress, student engagement and financial circumstances strongly contribute to predicting student outcomes.
- Variables such as mother's qualification, previous qualification grade and nationality contributed relatively little additional predictive value.
- Ablation analysis measures the contribution of individual predictors by removing them and retraining the model.
- In contrast, sensitivity analysis examines how changes in modelling assumptions affect model performance and the stability of its results.
#### Hyperparameter optimization
- The hyperparameter optimization produced a modest improvement in Random Forest performance, increasing the test Macro F1-score from 0.6737 to 0.6762 and balanced accuracy from 0.6713 to 0.6842. The optimized model demonstrated better balance across the three outcome categories, although accuracy decreased slightly. It continued to perform best in predicting Graduates, while identifying Enrolled students remained challenging. The optimized Random Forest is therefore a stronger candidate for the final model, subject to further validation and consideration of its ability to identify students at risk of dropping out.
- The optimized Random Forest outperformed the baseline and multinomial logistic regression, achieving 71.86% accuracy, 68.42% balanced accuracy and 67.62% Macro F1-score.
- It captured complex relationships between student characteristics but was less interpretable than logistic regression.
- However, it did not completely resolve classification difficulties, particularly for Enrolled and Dropout students.
- Potential risks include historical bias, data drift, privacy concerns and unequal prediction performance, requiring continuous monitoring and human oversight.

#### Reflections and recommendations
- Collect additional data on attendance, assignment completion, academic engagement, financial difficulties and subsequent student outcomes to improve predictions.
- The model would become untrustworthy if performance declines consistently, predictions become poorly calibrated or bias emerges across student groups.
- Monitor changes in student data distributions and regularly evaluate accuracy, Macro F1, balanced accuracy and class-specific recall.
- Update the model when performance deteriorates, student characteristics change significantly or a better validated model becomes available.
- Protect student privacy, prevent discrimination and ensure predictions support student assistance rather than automatically determining academic opportunities.



### NATURAL LANGUAGE PROCESSING
- The data was cleaned, tokenized, stop words were removed but negations were retained since they have a meaning in research papers.
- Using lemmatization, words were reduced  to their base or dictionary form while preserving their meaning.
Using Term Frequency–Inverse Document Frequency text were converted  into numerical values that machine-learning algorithms can process. higher importance was given  to words that are frequent in a particular document but less common across the entire collection of documents.
- In K means, K was set to 2 because it had a higher silhouette score hence indicating higher similarity among the test in that cluster.
- There was indirect integration to the dataset using  themes per text.

#### Major themes from NLP
- Cluster 1
The following were linked to high school dropout rates:
Low economic status , gender specific challenges like pregnancy among females and the need to work while studying among males, long distance to school, poor interpersonal relations, differing curricula, physical disorders and psychological disorders.
- Cluster 2
Focused more on effects of dropping out of school like:
High crime rate, high likelihood of being arrested, psychological issues. 
- An indirect link with the predictive model was created using fuzzy match. Fuzzy string matching was applied to explore possible relationships between themes identified from the research literature review.
#### Recommendations
- University management should use the model to identify students at risk of dropping out and provide early academic counselling, mentorship and financial support.
- Lecturers and academic departments should monitor first-semester academic performance and provide additional learning support where necessary.
- Monitor model performance using accuracy, balanced accuracy, Macro F1-score and dropout recall, comparing predictions with actual student outcomes.
- Monitor data drift and fairness across student groups, and retrain the model when performance declines or student characteristics and university policies change.
- Protect student privacy, prevent discrimination and ensure predictions guide supportive interventions rather than automated academic decisions.


