## Analytics and machine learning on the lakehouse

Analytics and machine learning on the lakehouse

A secure and well-governed data lakehouse gives Cymbal the foundation to generate powerful insights and predictions with machine learning.

Traditionally, building ML models required moving data from a data warehouse into a separate environment. This process was often slow, expensive, and created data silos.

In this lesson, you’ll explore how the Google Cloud lakehouse architecture enables Cymbal to perform advanced analytics and machine learning directly on its data. This approach is faster, more efficient, and more accessible.

BigQuery ML: Machine learning for data analysts

One of the most powerful tools in the Google Cloud analytics toolkit is BigQuery ML.
It allows data analysts and data scientists at Cymbal to build and deploy machine learning models using simple SQL queries. This makes machine learning accessible to more people, so you don't need to be an expert in Python or TensorFlow to create valuable predictive models.

Consider a use case for Cymbal:
predicting customer churn.

To identify customers who are at risk of not making another purchase, the marketing analytics team can use BigQuery ML and a few SQL statements.

Numbered divider
1

Feature engineering

The first step is to prepare the data. The analysts write a SQL query to create features, or signals, that might predict churn.

These could include the following fields:

recency: days since last purchase

frequency: purchases in the last year

monetary_value: total spent

days_since_first_purchase: customer tenure

Numbered divider
2

Model training

After the features are ready, they train a model with a single CREATE MODEL statement in SQL. For this binary classification problem (churn or no churn), a logistic regression or a boosted tree model is a good choice.

Review the sample code below.

SQL
CREATE OR REPLACE MODEL cymbal_ecommerce.customer_churn_predictor
OPTIONS(model_type='LOGISTIC_REG') AS
SELECT
customer_id,
recency,
frequency,
monetary_value,
(total_purchases > 1) AS will_return -- This is our label
FROM
cymbal_ecommerce.customer_purchase_summary;

BigQuery handles all the complexities of model training behind the scenes.

Numbered divider
3

Model evaluation

After the model is trained, the analysts evaluate its performance using the ML.EVALUATE function. This provides metrics like accuracy, precision, and recall helping them understand how well the model is performing.

Numbered divider
4

Prediction

The final step is to use the model to make predictions on new data. With the ML.PREDICT function, they can get a list of all customers and their probability of churning. This list can then be used to create targeted marketing campaigns to re-engage at-risk customers.

For Cymbal, BigQuery ML is a powerful tool. It allows the teams who are closest to the data to build predictive models, which leads to faster and more relevant insights.

CONTINUE