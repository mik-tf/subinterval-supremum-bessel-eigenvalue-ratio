PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := subinterval-supremum-bessel-eigenvalue-ratio.pdf

.PHONY: all check c99 figures pdf lean sums verify-sums clean

all: check c99 figures pdf

check: results/verify_bessel_supremum.txt results/boundary_scan.txt

results/verify_bessel_supremum.txt: code/verify_bessel_supremum.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

results/boundary_scan.txt: code/verify_boundary_scan.py code/verify_bessel_supremum.py
	@mkdir -p results
	$(PYTHON) -B $< > $@
	@tail -n 1 $@

c99: results/c99_cert_nu20.txt

results/c99_cert_nu20.txt: code/cert_nu20_interval.c code/run_c99_cert.sh
	@mkdir -p results
	bash code/run_c99_cert.sh > $@
	@tail -n 1 $@

figures:
	$(PYTHON) -B code/generate_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

# Needs elan. Fetches the Mathlib cache, then builds the project.
lean:
	cd lean && lake exe cache get && lake build

sums:
	find README.md paper.md $(PAPER_PDF) intro code figures lean/SubintervalSupremumBesselEigenvalueRatio lean/SubintervalSupremumBesselEigenvalueRatio.lean lean/Challenge.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json lean/README.md results PROVENANCE.md CITATION.cff LICENSE LICENSE-paper.md Makefile -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
