# EVT Software Test Analytics - Power BI Solution

This project provides a synthetic dataset and Power BI model design for monitoring software validation in embedded systems (Automotive/Industrial focus).

## Project Structure
- `data_generator.py`: Python script to generate CSV datasets with realistic engineering distributions (failure ramp-down, release ramp-up).
- `Requirements.csv`: ASIL-mapped requirements.
- `TestCases.csv`: Traceability mapping.
- `TestExecutions.csv`: 8,000+ execution records across multiple projects.
- `Defects.csv`: Lifecycle tracked defects with root cause categories.

## Setup
1. **Data Generation**: Run `python3 data_generator.py` to refresh the CSV files.
2. **Power BI Import**:
   - Open Power BI Desktop.
   - Import the 4 CSV files.
   - Establish relationships based on IDs (Star Schema).
3. **DAX Implementation**: Use the formulas in `brain/dax_measures.md` to create Calculated Measures.

## Key Metrics
- **Release Readiness**: Weighted index of pass rate, coverage, and open blockers.
- **Verification Coverage**: ISO 26262 aligned traceability.
- **Defect MTTR**: Mean time to resolution for engineering triage.
