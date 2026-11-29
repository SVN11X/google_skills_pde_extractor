# Data governance and security in a unified platform

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631460` (kind: `document`, order: 23)
- Chunks: 10 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631460

## [page] Advanced Lakehouse Patterns and Data Governance - Data governance and security in a unified platform | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `bfcc531a511a8f10` | Provenance: `extracted_page`

# Advanced Lakehouse Patterns and Data Governance - Data governance and security in a unified platform | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631460

Download document

Previous

Next

## [recovered_document] document: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `66773c6a8cdf7102` | Provenance: `recovered_local_resource`

## Data governance and security in a unified platform

Data governance and security in a unified platform

For a global online retailer like Cymbal, managing data responsibly is not just a technical task, it is a core business function.

They handle vast amounts of customer data, sales transactions, and inventory information. Ensuring this data is accurate, discoverable, and secure is crucial for personalized marketing and efficient supply chain management.

This lesson discusses the Google Cloud tools and practices that enable robust data governance and security.

Numbered divider
1

Knowledge Catalog – The metadata hub

Select each accordion heading to expand and read more details.

Why metadata matters
Knowledge Catalog for Cymbal
Business impact
Numbered divider
2

Sensitive Data Protection

Cymbal has a responsibility to protect its customers' sensitive information, such as names, addresses, and credit card numbers. A data breach can damage their reputation and lead to significant financial penalties. Sensitive Data Protection is an essential tool for this purpose.

1
2
3
1 of 5

Sensitive Data Protection allows Cymbal to automatically discover, classify, and protect sensitive data across their lakehouse. Let's learn more about each function.

START
2 of 5
1
Discovery

Cymbal runs scans on BigQuery tables and Cloud Storage buckets to identify sensitive data. For example, they can configure a scan to look for patterns that match credit card numbers or email addresses.

3 of 5
2
Classification

Once identified, data is classified by sensitivity level. This ensures the right security controls are applied.

4 of 5
3
Protection

## [recovered_document] document: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `bfad4952c522cc1a` | Provenance: `recovered_local_resource`

For protection, Cymbal can use techniques like masking or tokenization to de-identify the data. For instance, a customer support representative might only see the last four digits of a credit card number, while the full number is replaced with a non-sensitive token.

5 of 5
Summary

This proactive approach to data protection allows Cymbal to use their data for analytics and machine learning without exposing sensitive information.

START AGAIN
Numbered divider
3

Identity and Access Management (IAM)

Controlling data access is a cornerstone of effective governance. Identity and Access Management (IAM) in Google Cloud provides the foundation for access control.

Cymbal follows the principle of least privilege, meaning users are given only the minimum access necessary to perform their jobs. For their lakehouse, this translates to specific IAM best practices for each Google Cloud service.

Flip each card below to learn more.

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

Numbered divider
4

Fine-grained security

Cymbal applies row-level and column-level security for even greater control:

## [recovered_document] document: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `8c36f1dac420a7ab` | Provenance: `recovered_local_resource`

Column-level security: Restricts access to specific columns in a table. For example, a marketing analyst might be able to access a customer's purchase history but not their contact information. This is effective for protecting Personally Identifiable Information (PII).

Row-level security: Filters which rows a user can access. A regional sales manager for North America, for instance, would only have access to sales data for that region. This is particularly useful for large, multinational companies like Cymbal.

For Lakehouse tables in Cloud Storage, dynamic data masking can also be applied.

The next lesson provides a demonstration of how to use Sensitive Data Protection to find Personally Identifiable Information (PII) in a dataset.

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `9c5fe5de1264e82d` | Provenance: `visible_rise_state_not_full_coverage`

# Data governance and security in a unified platform

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631460
Identificador Rise: `pCn0_Vi8l9a32WoDhwXqvSyMqysx8jqI`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmfavzvqb00bp3j7h5bhlhnw0`

For a global online retailer like Cymbal, managing data responsibly is not just a technical task, it is a core business function.

## Bloque `cmfaw1ktj00db3j7h06dfbj98`

They handle vast amounts of customer data, sales transactions, and inventory information. Ensuring this data is accurate, discoverable, and secure is crucial for personalized marketing and efficient supply chain management.

## Bloque `RcV7-PdN9Jinp1Uvjl2I5SZraJ6uHzq1`

*(sin texto visible)*

## Bloque `pyyqsQoC3EMjdmPTkCAsbea2cxo9P6x9`

This lesson discusses the Google Cloud tools and practices that enable robust data governance and security.

## Bloque `UKl3Q4cutGNYthjri8WpVr65ssXUGsG1`

Numbered divider
1

## Bloque `-ZYNz20lsVvFXq06peGV4hFC4egGxfFd`

Knowledge Catalog – The metadata hub

Select each accordion heading to expand and read more details.

## Bloque `cmfb5a0gl006b3j7dngzirsnj`

Why metadata matters
Knowledge Catalog for Cymbal
Business impact

### Estado visible: Why metadata matters

Why metadata matters

Metadata is data about data. It identifies:

who created the data,

when it was created,

what it contains,

how it relates to other data,

who owns it, and

its security sensitivity.

Knowledge Catalog for Cymbal
Business impact

### Estado visible: Knowledge Catalog for Cymbal

Why metadata matters
Knowledge Catalog for Cymbal

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `a0cef7f8d88e7649` | Provenance: `visible_rise_state_not_full_coverage`

Without a centralized metadata system, data management can be difficult. Knowledge Catalog provides a unified metadata hub. For Cymbal, Knowledge Catalog acts as a universal catalog for all their data assets, whether they reside in BigQuery, Cloud Storage, or Lakehouse.

For Cymbal's data analysts, this centralized catalog is critical. Instead of searching through different systems to find the required datasets, they use the Knowledge Catalog to discover data, understand data lineage, and manage and augment metadata.

Business impact

### Estado visible: Business impact

Why metadata matters
Knowledge Catalog for Cymbal
Business impact

By providing a single reference source, Knowledge Catalog helps Cymbal manage data at scale while ensuring consistency and quality.

## Bloque `8unD2kx__wBb0zxpmCB3UcNZ1ajhghtL`

*(sin texto visible)*

## Bloque `cmfc6ixxn00753j7hkn04b0sp`

Numbered divider
2

## Bloque `eVDNhN_5NMcHe135C68KzRblFCd8Ag4_`

Sensitive Data Protection

Cymbal has a responsibility to protect its customers' sensitive information, such as names, addresses, and credit card numbers. A data breach can damage their reputation and lead to significant financial penalties. Sensitive Data Protection is an essential tool for this purpose.

## Bloque `cmfc6yrfo00903j7hcpknnrom`

1
2
3
1 of 5

Sensitive Data Protection allows Cymbal to automatically discover, classify, and protect sensitive data across their lakehouse. Let's learn more about each function.

START
2 of 5
1
Discovery

Cymbal runs scans on BigQuery tables and Cloud Storage buckets to identify sensitive data. For example, they can configure a scan to look for patterns that match credit card numbers or email addresses.

3 of 5
2
Classification

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `165c8a15ecfefc92` | Provenance: `visible_rise_state_not_full_coverage`

Once identified, data is classified by sensitivity level. This ensures the right security controls are applied.

4 of 5
3
Protection

For protection, Cymbal can use techniques like masking or tokenization to de-identify the data. For instance, a customer support representative might only see the last four digits of a credit card number, while the full number is replaced with a non-sensitive token.

5 of 5
Summary

This proactive approach to data protection allows Cymbal to use their data for analytics and machine learning without exposing sensitive information.

START AGAIN

## Bloque `RTgayEuKKRcTPoZzDx13YugT2ai4oYzl`

*(sin texto visible)*

## Bloque `cmfc7a1u4017c3j7hal5lv6mn`

Numbered divider
3

## Bloque `IqwVVVh_Lp-C18lZwKTEbeH1tpN5eM4-`

Identity and Access Management (IAM)

Controlling data access is a cornerstone of effective governance. Identity and Access Management (IAM) in Google Cloud provides the foundation for access control.

Cymbal follows the principle of least privilege, meaning users are given only the minimum access necessary to perform their jobs. For their lakehouse, this translates to specific IAM best practices for each Google Cloud service.

Flip each card below to learn more.

## Bloque `J8wHBZdw06vveSMK-Yj2YwFCw8hL4fIm`

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `133702a1418397ad` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: control 0

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

### Estado visible: control 1

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

### Estado visible: control 2

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

### Estado visible: control 3

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `d5ec44d799bdcb2a` | Provenance: `visible_rise_state_not_full_coverage`

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

### Estado visible: control 4

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

### Estado visible: control 5

Click to flip

Cloud Storage

Click to flip

Access controlled at the bucket level.

Typically restricted to engineers and service accounts responsible for data ingestion.

Click to flip

BigQuery

Click to flip

Granular IAM control at dataset and table level.

Analysts: read-only access to curated sales data.

Data scientists: create/modify tables in sandbox datasets.

Click to flip

Lakehouse

Click to flip

Extends BigQuery’s fine-grained security to Cloud Storage data. This provides a significant advantage.

## Bloque `1QLDfZ0Dmbqp_QqwNLkp6AtBzuXOhd41`

Numbered divider
4

## Bloque `cmfc7ms7701ns3j7hmhco2omw`

Fine-grained security

Cymbal applies row-level and column-level security for even greater control:

## [rise_deep_observation] Observación: 631460
Source: https://www.skills.google/paths/16/course_templates/54/documents/631460
ID: `6da7b340ab8006d5` | Provenance: `visible_rise_state_not_full_coverage`

Column-level security: Restricts access to specific columns in a table. For example, a marketing analyst might be able to access a customer's purchase history but not their contact information. This is effective for protecting Personally Identifiable Information (PII).

Row-level security: Filters which rows a user can access. A regional sales manager for North America, for instance, would only have access to sales data for that region. This is particularly useful for large, multinational companies like Cymbal.

For Lakehouse tables in Cloud Storage, dynamic data masking can also be applied.

## Bloque `cmfca42r101pa3j7huds8p9lk`

*(sin texto visible)*

## Bloque `cmfc7lttz01c63j7h0zzesdgo`

*(sin texto visible)*

## Bloque `cmfca71hb01qh3j7h5vtah2yy`

The next lesson provides a demonstration of how to use Sensitive Data Protection to find Personally Identifiable Information (PII) in a dataset.

Imagen visible: `images/104448619d062089.png`
Descripción:

Imagen visible: `images/5f06efcacb79f264.png`
Descripción:

Imagen visible: `images/1cab136f5c35ee63.png`
Descripción:

Imagen visible: `images/d1747217fcb67d0f.png`
Descripción:

Imagen visible: `images/7c098b1725021303.png`
Descripción:

