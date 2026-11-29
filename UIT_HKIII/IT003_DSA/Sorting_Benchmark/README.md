# Sorting Benchmark — IT003
Core C++17 implementation of Selection, Insertion, Heap, Quick and Merge Sort.
This branch contains the initial C++ benchmark module; the full dataset, CSV results, Python scripts and report are in the separate assignment archive.
```sh
c++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -Iinclude src/main.cpp src/sorting.cpp -o benchmark
./benchmark --test
./benchmark quick path/to/testcase.txt
```
Input: n followed by n integers. Output: validated sorting time in seconds. The reference implementation is std::sort, excluded from timing. No personal identifiers or report are included in this public branch.
