# AWS Implementation
### Stack
S3 → AWS Glue → Redshift → Power BI

### Steps
1. Upload synthetic CSVs to S3 (`raw/` prefix).
2. Create Glue Job to run `scripts/etl_script.py`.
3. Load transformed data to Redshift using `sql/cloud_star_schema.sql`.
4. Visualize in Power BI and publish to Hostinger.
