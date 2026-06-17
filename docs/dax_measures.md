# DAX Measures & Business Rationale

## Core Testing Metrics

### 1. Test Pass Rate (%)
```dax
Test Pass Rate = 
DIVIDE(
    CALCULATE(COUNT(TestExecutions[Execution ID]), TestExecutions[Result] = "Pass"),
    COUNT(TestExecutions[Execution ID]),
    0
)
```
**Rationale**: Primary indicator of software stability. Low pass rates indicate high regression or unstable features.

### 2. Test Coverage (%)
```dax
Test Coverage = 
DIVIDE(
    DISTINCTCOUNT(TestExecutions[Test Case ID]),
    DISTINCTCOUNT(TestCases[Test Case ID]),
    0
)
```
**Rationale**: Measures the breadth of testing. High pass rate is meaningless if only 10% of test cases have been run.

### 3. Requirement Verification Coverage (%)
```dax
Req Verification Coverage = 
VAR VerifiedReqs = CALCULATE(DISTINCTCOUNT(Requirements[Requirement ID]), FILTER(Requirements, [Status] = "Verified"))
RETURN DIVIDE(VerifiedReqs, COUNTROWS(Requirements), 0)
```
**Rationale**: Essential for regulatory compliance (ISO 26262 / ASPICE). Ensures every requirement has a passing test.

---

## Defect Metrics

### 4. Open Defects
```dax
Open Defects = CALCULATE(COUNT(Defects[Defect ID]), Defects[Status] IN {"Open", "In Progress"})
```
**Rationale**: Current backlog of items blocking release.

### 5. Critical Open Defects
```dax
Critical Open Defects = CALCULATE([Open Defects], Defects[Severity] = "Critical")
```
**Rationale**: High-risk items that must be resolved before SOP (Start of Production).

### 6. Mean Time To Resolution (MTTR) - Days
```dax
MTTR = AVERAGEX(
    FILTER(Defects, NOT(ISBLANK(Defects[Closed Date]))),
    DATEDIFF(Defects[Created Date], Defects[Closed Date], DAY)
)
```
**Rationale**: Efficiency of the engineering triage and fix process.

---

## Strategic Project Metrics

### 7. Release Readiness Score
```dax
Release Readiness Score = 
([Test Pass Rate] * 0.4) + ([Test Coverage] * 0.3) + ([Req Verification Coverage] * 0.3) - ([Critical Open Defects] * 0.05)
```
**Rationale**: A weighted index for managers to quickly gauge if the project is ready for the next gate review.

### 8. Weekly Testing Velocity
```dax
Weekly Velocity = 
CALCULATE(
    COUNT(TestExecutions[Execution ID]),
    DATESINPERIOD('Date'[Date], LASTDATE('Date'[Date]), -7, DAY)
)
```
**Rationale**: Monitors team throughput. Useful for detecting burnout or bottlenecks.

### 9. Failed Tests Last 30 Days
```dax
Failed Tests 30D = 
CALCULATE(
    COUNT(TestExecutions[Execution ID]),
    TestExecutions[Result] = "Fail",
    DATESINPERIOD('Date'[Date], LASTDATE('Date'[Date]), -30, DAY)
)
```
**Rationale**: Identifies recent regressions which are often the most expensive to fix.

### 10. Defect Density
```dax
Defect Density = DIVIDE([Open Defects], DISTINCTCOUNT(TestCases[Test Case ID]), 0)
```
**Rationale**: Normalizes defect count against project size. Highlights "buggy" modules.
