# Telecom Customer Churn — Streaming & Operational Pipeline (Part A)

Real-time event-driven data pipeline and baseline ML prediction service for telecom customer churn analysis.

## Architecture Overview

```text
Kaggle Seed CSV ──▶ Python Producer ──▶ Apache Kafka (KRaft) ──▶ Python Consumer ──▶ PostgreSQL
                                                                       │
                                                                 [DLQ Topic]