# Results — Experiment 8

The following values are transcribed from the supplied `results.csv`.

| Mode | Batch size | Epochs | Avg. epoch time (s) | Total time (s) | Final accuracy (%) | Peak GPU memory (MB) |
|---|---:|---:|---:|---:|---:|---:|
| FP32 | 128 | 5 | 6.18 | 50.83 | 63.76 | 4958 |
| AMP | 128 | 5 | 3.56 | 38.73 | 64.77 | 2159 |
| AMP | 64 | 5 | 3.90 | 36.41 | 71.57 | 2158 |
| AMP | 128 | 5 | 3.56 | 20.44 | 65.94 | 769 |
| AMP | 256 | 5 | 3.58 | 20.83 | 65.36 | 769 |

## Interpretation
- In the supplied FP32/AMP batch-128 pair, AMP records a lower average epoch time and lower peak GPU memory, with a slightly higher final accuracy.
- Among the supplied AMP batch-size rows, batch size 64 has the highest recorded final accuracy (71.57%).
- These are recorded observations from the provided CSV. The rows include repeated batch-size/mode combinations with differing totals and memory values, so they should be treated as separate runs rather than silently combined.
