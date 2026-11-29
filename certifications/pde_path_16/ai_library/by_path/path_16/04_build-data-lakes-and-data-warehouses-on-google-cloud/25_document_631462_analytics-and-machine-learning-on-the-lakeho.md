# Analytics and machine learning on the lakehouse

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631462` (kind: `document`, order: 25)
- Chunks: 6 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631462

## [page] Advanced Lakehouse Patterns and Data Governance - Analytics and machine learning on the lakehouse | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `d52df871d9aa65ae` | Provenance: `extracted_page`

# Advanced Lakehouse Patterns and Data Governance - Analytics and machine learning on the lakehouse | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631462

Download document

Previous

Next

## [recovered_document] document: 631462
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `bdfa9f5a13726b3e` | Provenance: `recovered_local_resource`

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

## [recovered_document] document: 631462
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `4b2a73295f83a322` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 631462
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `31156502f1c0e630` | Provenance: `visible_rise_state_not_full_coverage`

# Analytics and machine learning on the lakehouse

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631462
Identificador Rise: `3gvphQGuH4ozoMyZEsvLXvjTgOJhLtX3`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `7IEqjcZhgeG2fpxaIT7K-u8ig0P8O3Qi`

A secure and well-governed data lakehouse gives Cymbal the foundation to generate powerful insights and predictions with machine learning.

## Bloque `imOSrb-2FlnvkrrGQEH55Fj4mNRhBXxb`

Traditionally, building ML models required moving data from a data warehouse into a separate environment. This process was often slow, expensive, and created data silos.

In this lesson, you’ll explore how the Google Cloud lakehouse architecture enables Cymbal to perform advanced analytics and machine learning directly on its data. This approach is faster, more efficient, and more accessible.

## Bloque `t6fhmYc8EA-K9HMkAG4Wmk5ek_kv_-ko`

*(sin texto visible)*

## Bloque `_Gq5Y3t9rHENka8i5I9gTUvGazgbsg8Z`

BigQuery ML: Machine learning for data analysts

One of the most powerful tools in the Google Cloud analytics toolkit is BigQuery ML.
It allows data analysts and data scientists at Cymbal to build and deploy machine learning models using simple SQL queries. This makes machine learning accessible to more people, so you don't need to be an expert in Python or TensorFlow to create valuable predictive models.

## Bloque `cmfcdju6k05gs3j7hqcgjqn0t`

*(sin texto visible)*

## Bloque `cmfcdg2sz05g73j7h8ivbq1nb`

Consider a use case for Cymbal:
predicting customer churn.

## Bloque `tM6fFCPiJAzPDf4Ew7fcpbl21zv8gixQ`

To identify customers who are at risk of not making another purchase, the marketing analytics team can use BigQuery ML and a few SQL statements.

## [rise_deep_observation] Observación: 631462
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `a390c83041a97c9d` | Provenance: `visible_rise_state_not_full_coverage`

## Bloque `feXelBlvTzuSlkDTQm10OEY6EJX92MMb`

*(sin texto visible)*

## Bloque `y2sjMy8MBArLPDyqvNZ8SrU9SfHDy0Jz`

Numbered divider
1

## Bloque `43ndgLEP5QAwrUV1oT5Ecpk1Un8SUy9W`

Feature engineering

The first step is to prepare the data. The analysts write a SQL query to create features, or signals, that might predict churn.

These could include the following fields:

## Bloque `cmfcy0qmp00ca3j7egjrf6bo3`

recency: days since last purchase

frequency: purchases in the last year

monetary_value: total spent

days_since_first_purchase: customer tenure

## Bloque `8wGwB8BoApDrT7B4FyRvfsb75rG7VE04`

*(sin texto visible)*

## Bloque `cmfcy2ldi00f43j7ezu9xrjuk`

Numbered divider
2

## Bloque `cmfcy6qss00gz3j7eitwhbj40`

Model training

After the features are ready, they train a model with a single CREATE MODEL statement in SQL. For this binary classification problem (churn or no churn), a logistic regression or a boosted tree model is a good choice.

Review the sample code below.

## Bloque `cmfcy9izl00k83j7eqsjyb32y`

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

## Bloque `cmfcycav800lk3j7eok5u28b0`

BigQuery handles all the complexities of model training behind the scenes.

## Bloque `KMyz04flift_4n56ZT8yJLtaQcxVv-Sw`

*(sin texto visible)*

## Bloque `WUbUq-yijx7MzhwEDoR070uksjuKBx-3`

Numbered divider
3

## Bloque `cmfcydpgy00m93j7ee03bt9zg`

Model evaluation

## [rise_deep_observation] Observación: 631462
Source: https://www.skills.google/paths/16/course_templates/54/documents/631462
ID: `a112c2d5fd56fed3` | Provenance: `visible_rise_state_not_full_coverage`

After the model is trained, the analysts evaluate its performance using the ML.EVALUATE function. This provides metrics like accuracy, precision, and recall helping them understand how well the model is performing.

## Bloque `cmfcylzu702g407hz7asqevy9`

*(sin texto visible)*

## Bloque `cmfcyegwm00n03j7ezwj7oulz`

Numbered divider
4

## Bloque `cmfcyfv9n00nw3j7eeaxclfn4`

Prediction

The final step is to use the model to make predictions on new data. With the ML.PREDICT function, they can get a list of all customers and their probability of churning. This list can then be used to create targeted marketing campaigns to re-engage at-risk customers.

## Bloque `cmfcyoddx01953j7ewh789q52`

*(sin texto visible)*

## Bloque `cmfcylzu702g507hz2ivd8bpi`

For Cymbal, BigQuery ML is a powerful tool. It allows the teams who are closest to the data to build predictive models, which leads to faster and more relevant insights.

## Bloque `cmfcylzu702g607hz5twrbpe8`

*(sin texto visible)*

## Bloque `cmfcypnwg01qi3j7ebjo35uiu`

CONTINUE

Imagen visible: `images/c6d2592f65d0fe3a.png`
Descripción:

Imagen visible: `images/1cab136f5c35ee63.png`
Descripción:

Imagen visible: `images/5f06efcacb79f264.png`
Descripción:

Imagen visible: `images/1d32bb6bd3d12f6d.png`
Descripción:

Imagen visible: `images/b94034a2e89ea9aa.png`
Descripción:

Imagen visible: `images/7c098b1725021303.png`
Descripción:

