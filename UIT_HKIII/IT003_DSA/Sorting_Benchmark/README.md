# Sorting Benchmark — IT003

Experimental comparison of Selection, Insertion, Heap, Quick and Merge Sort. C++17 algorithms, Python orchestration, CSV results and LaTeX report.

## Reproduce

```sh
python3 -m pip install -r requirements.txt
make test
make data
python3 scripts/run.py --timeout 300
make report
```

XeLaTeX and DejaVu Serif/Sans fonts are required for PDF compilation. On macOS use a virtual environment for Python dependencies; use `make CXX=clang++` if preferred. The default run uses a 300-second **process wall-clock** timeout; this can take considerable time. `--timeout 2` reproduces the pilot policy used in the included Linux results. `--repeats 5 --slow-repeats 1` are defaults. No timing values are substituted for timeouts.

Data: 21 random sizes from 100 to 1,000,000 plus 15 distribution cases. Format: first integer n, followed by n integers. `testcases/manifest.csv` stores seed and SHA-256. `results/raw_results.csv` stores every attempted run; `summary.csv` aggregates the median only when all planned repetitions pass. `make test` verifies 1,545 cases against std::sort. The five algorithms run on identical copies, and only sorting is timed by steady_clock. The watchdog also includes I/O and validation. Quick Sort uses middle pivot, 3-way partition and smaller-side recursion; Merge Sort allocates one buffer.

## V2 repository status

- The V2 LaTeX source, generated tables, both original measurement CSVs and the complete 36-case integrity manifest are committed.
- Thirty testcase files are committed, with matching Git blob hashes. The six large random files (500,000 through 1,000,000 elements) and compiled PDF/PNG artifacts are in the full V2 assignment ZIP; their direct transfer was not completed.
- Run `make data` to regenerate all 36 datasets deterministically. Run `make report` to rebuild charts and the PDF from the included measurements, without rerunning the benchmark.

The supplied measurements are from Linux x86-64, not a MacBook M2; rerun and regenerate the report on your chosen machine if needed. The report is the individual V2 revision.
