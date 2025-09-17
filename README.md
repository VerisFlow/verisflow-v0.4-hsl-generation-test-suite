# VerisFlow HSL Generation Test Suite

This repository contains the complete dataset, generated code, and trace logs for the performance evaluation of **VerisFlow v0.4.0-alpha.22**, as detailed in our comprehensive test report. The primary goal of this test was to benchmark the accuracy and reliability of AI-based HSL (Hamilton Standard Language) method generation from structured worklists using the `gemini-2.5-flash` API.

This dataset is made public to ensure transparency, allow for full reproducibility of our results, and serve as a benchmark for future improvements.

**For a detailed analysis and conclusions, please see the full [Test Report](https://www.verisflow.com/report-v04).**

## Test Summary

The evaluation was conducted in two rounds, each using the same 100 randomly generated worklists.

* **Round 1:** Utilized the prompt builder from VerisFlow v0.3.60.
* **Round 2:** Utilized an optimized prompt builder designed for greater clarity and precision.

The results demonstrate a significant improvement in success rates after prompt optimization:

| Round | Success Count | Failures (Syntax Error) | Failures (Simulation Failed) | Success Rate |
| :--- | :--- | :--- | :--- | :--- |
| **1st Round** | 65 | 27 | 8 | 65% |
| **2nd Round** | 92 | 4 | 4 | 92% |

## Repository Structure

The test assets are organized as follows. The source worklists are located in the `generated_worklists` directory and were created using the `generate_worklists.py` script. The results for each test round are in their respective `round-1` and `round-2` directories, with generated code and simulation logs separated into `hsl` and `trace_log` subdirectories.

```
/
├── generated_worklists/      # Contains all 100 source worklist files (e.g., worklist_001.csv)
├── round-1/
│   ├── hsl/                  # Contains HSL methods generated in round 1
│   └── trace_log/            # Contains trace logs from simulation in round 1
├── round-2/
│   ├── hsl/                  # Contains HSL methods generated in round 2
│   └── trace_log/            # Contains trace logs from simulation in round 2
├── generate_worklists.py     # Python script used to generate the worklists
└── README.md
```

## How to Use This Dataset

You can use this dataset to:

* **Verify our findings:** Independently run the generated HSL methods and compare the trace logs against the worklists. However, running HSL methods needs addtional libraries.
* **Analyze failures:** Examine the worklists and generated code for the failed cases to understand the limitations and edge cases.
* **Benchmark future improvements:** Use this suite as a regression test to ensure that future updates to VerisFlow do not introduce new issues and to quantify performance gains.

---
*This test was conducted by Dr.-Ing. Xianghua Chu, MBA on September 16, 2025.*