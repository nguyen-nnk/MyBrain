CXX ?= g++
CXXFLAGS ?= -std=c++17 -O2 -Wall -Wextra -Wpedantic
.PHONY: all test clean data run report
all: benchmark
benchmark: src/main.cpp src/sorting.cpp include/sorting.h
	$(CXX) $(CXXFLAGS) -Iinclude src/main.cpp src/sorting.cpp -o $@
test: benchmark
	./benchmark --test
data:
	python3 scripts/generate.py
run: benchmark data test
	python3 scripts/run.py
report:
	python3 scripts/plot.py
	python3 scripts/report.py
	cd report && xelatex -interaction=nonstopmode -halt-on-error main.tex && xelatex -interaction=nonstopmode -halt-on-error main.tex
clean:
	rm -f benchmark
