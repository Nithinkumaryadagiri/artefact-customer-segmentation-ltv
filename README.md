# Customer Segmentation and Lifetime Value Consulting Analytics

Synthetic learning project built for a job description. Not production or employer work.

## Architecture
```mermaid
flowchart LR
 A[Synthetic data] --> B[Validation]
 B --> C[Scoring]
 C --> D[Review queue]
 D --> E[Monitoring]
```

## Run
`python3 main.py` and `python3 -m pytest -q`

Metrics, thresholds, failure modes and human review are documented for learning and interview explanation.
