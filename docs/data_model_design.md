# Power BI Data Model Design

## Overview
The data model follows a Star Schema architecture optimized for traceability between Requirements and Test Executions.

## Star Schema Relationships

| From Table | To Table | Relationship | Key Column |
| :--- | :--- | :--- | :--- |
| **Requirements** (Dim) | **TestCases** (Fact/Dim) | One-to-Many (1:*) | `Requirement ID` |
| **TestCases** (Fact/Dim) | **TestExecutions** (Fact) | One-to-Many (1:*) | `Test Case ID` |
| **TestCases** (Fact/Dim) | **Defects** (Fact) | One-to-Many (1:*) | `Test Case ID` |
| **DateTable** (Dim) | **TestExecutions** (Fact) | One-to-Many (1:*) | `Date` <-> `Execution Date` |
| **DateTable** (Dim) | **Defects** (Fact) | One-to-Many (1:*) | `Date` <-> `Created Date` |

> [!NOTE]
> `TestCases` acts as a bridging table if we want to filter executions by requirements. In Power BI, we ensure bi-directional cross-filtering is NOT used; instead, we rely on the 1:* chain.

## Power Query Transformations (M)

### Common Steps (All Tables)
- Promote Headers.
- Change Typings (IDs to Text, Dates to Date, Boolean-like to Text).

### Requirements Table
- Add conditional column `Risk Level`: `if [Safety Critical] = "Yes" then 3 else 1`.

### TestExecutions Table
- Filter out "Not Run" results if needed for Pass Rate calculations, or keep as a baseline for coverage.
- Add `Age (Days)` column for defect aging.

### Date Table (DAX or PQ)
- Generate a continuous date range from 2025-01-01 to 2026-12-31.
- Include `FY Quarter`, `Month Name`, `Week Number`.

## Metadata
- **Source**: Local CSV Files.
- **Refresh Frequency**: Weekly (simulated).
