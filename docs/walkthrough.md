# Final Walkthrough: Software Validation Analytics Dashboard

This document summarizes the complete Power BI solution designed for monitoring software validation in embedded systems projects.

## 1. Synthetic Data Summary
We generated four CSV datasets with realistic engineering patterns:
- **Requirements (250 items)**: Includes Safety Critical (ASIL) flags and categories like "Braking Control".
- **Test Cases (1200 items)**: Linked to requirements with priorities (P1-P3).
- **Test Executions (8000 items)**: Weighted frequency towards project milestones; higher failure rates in early development phases.
- **Defects (400 items)**: Linked to tests, featuring root cause analysis and improving closure rates over time.

## 2. Integrated Data Model
The model uses a **Star Schema** to ensure high-performance slicing by Phase, Project, and Safety Level.

![Executive Dashboard Mockup](/home/lloyd/.gemini/antigravity/brain/6a19fe08-f793-476e-b843-7999186d2dcc/executive_overview_mockup_1781687206434.png)
*Figure 1: Executive Project Overview - Dark Mode Corporate Design*

## 3. Key Performance Indicators
The solution implements 10 strategic DAX measures, including:
- **Release Readiness Score**: A weighted index combining Pass Rate, Coverage, and Critical Defects.
- **MTTR (Mean Time To Resolution)**: Measures engineering efficiency in resolving blockers.
- **Requirement Verification Coverage**: Ensures 100% traceability for safety-critical requirements.

## 4. Dashboard Page Strategy

````carousel
### Executive Project Overview
High-level KPIs and project health tables. Designed for 5-minute status updates in weekly syncs.
<!-- slide -->
### Test Execution Analytics
Detailed trends of pass/fail results. Allows filtering by Build Version to see regression impacts.
<!-- slide -->
### Defect Analytics
Deep dive into severity distribution and root causes. Identifies bottlenecks in the fix/verify cycle.
<!-- slide -->
### Requirements Coverage
Traceability matrix. Highlighting "Gap" requirements with no associated test cases.
<!-- slide -->
### Engineering Management
Workload balancing and testing velocity to predict if milestones will be hit.
````

## 5. Technical Files
- [data_generator.py](file:///home/lloyd/evt-software-test-analytics/data_generator.py) (Python Script)
- [data_model_design.md](file:///home/lloyd/.gemini/antigravity/brain/6a19fe08-f793-476e-b843-7999186d2dcc/data_model_design.md) (Architecture)
- [dax_measures.md](file:///home/lloyd/.gemini/antigravity/brain/6a19fe08-f793-476e-b843-7999186d2dcc/dax_measures.md) (Formulas & Rationale)
- [Requirements.csv](file:///home/lloyd/evt-software-test-analytics/Requirements.csv) (Sample Data)

## 6. Engineering Authenticity & Realism
To ensure the dashboard reflects real-world engineering constraints rather than "perfect" synthetic data, we've implemented:
- **Traceability Gaps**: ~8% of requirements are intentionally orphans (no linked tests) to simulate early-stage project reality.
- **Localized Failure Clusters**: A simulated "bad hardware week" in Oct 2025 creates a failure spike, testing the dashboard's ability to highlight transient risks.
- **Industry Lexicon**: Switched to shorthand terminology (`ASIL`, `CRIT`, `IF_Mismatch`) common in automotive and industrial embedded environments.
- **Messy CI Tags**: Build versions include hotfix suffixes and non-linear progressions.

> [!NOTE]
> This data profile is designed to challenge the Power BI model's filtering and trend-line capabilities, ensuring it remains useful even when the underlying process is noisy.
