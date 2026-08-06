# =====================================================================
#  Interview Prep archive --- build system
#
#    make            build every document into dist/
#    make quick      build only documents whose .tex is newer than its .pdf
#    make FILE=path/to/doc.tex   build a single document
#    make watch FILE=path/to/doc.tex   rebuild on save (needs latexmk -pvc)
#    make verify     compile everything and fail loudly on the first error
#    make python     run the Python snippet assertions
#    make clean      remove build artefacts
#    make list       show every document in the archive
# =====================================================================

SHELL     := /bin/bash
TEXFILES  := $(shell find . -name '*.tex' -not -path './shared/*' | sort)
PDFFILES  := $(TEXFILES:.tex=.pdf)
DIST      := dist
LATEXMK   := latexmk -pdf -interaction=nonstopmode -halt-on-error

.PHONY: all quick verify python clean list watch help

all: $(PDFFILES) collect
	@echo "Build complete. PDFs collected in $(DIST)/"

# Pattern rule: each PDF depends on its source and on the shared preamble,
# so editing quantprep.sty correctly rebuilds the whole archive.
%.pdf: %.tex shared/quantprep.sty
	@echo "  -> $<"
	@cd $(dir $<) && $(LATEXMK) $(notdir $<) > /dev/null 2>&1 \
		|| { echo "FAILED: $<"; sed -n '/^!/,+4p' $(basename $(notdir $<)).log | head -20; exit 1; }

quick:
	@$(MAKE) --no-print-directory all

# Build one document: make FILE=04-options/volatility.tex
ifdef FILE
single:
	@cd $(dir $(FILE)) && $(LATEXMK) $(notdir $(FILE))
watch:
	@cd $(dir $(FILE)) && latexmk -pdf -pvc -interaction=nonstopmode $(notdir $(FILE))
endif

collect:
	@mkdir -p $(DIST)
	@for f in $(PDFFILES); do \
		if [ -f "$$f" ]; then cp "$$f" "$(DIST)/$$(basename $$f)"; fi; \
	done

# Full clean rebuild with explicit pass/fail per document.
verify:
	@echo "Verifying $(words $(TEXFILES)) documents..."
	@ok=0; ko=0; \
	for f in $(TEXFILES); do \
		d=$$(dirname $$f); n=$$(basename $$f); \
		( cd $$d && latexmk -C $$n >/dev/null 2>&1; \
		  latexmk -pdf -interaction=nonstopmode $$n >/dev/null 2>&1 ) \
		&& { printf "  \033[32mOK\033[0m    %s\n" "$$f"; ok=$$((ok+1)); } \
		|| { printf "  \033[31mFAIL\033[0m  %s\n" "$$f"; \
		     sed -n '/^!/,+4p' "$${f%.tex}.log" | head -12; ko=$$((ko+1)); }; \
	done; \
	echo "-----"; echo "passed: $$ok   failed: $$ko"; \
	[ $$ko -eq 0 ]

python:
	@python3 07-python/verify_snippets.py

clean:
	@find . \( -name '*.aux' -o -name '*.log' -o -name '*.out' -o -name '*.toc' \
		-o -name '*.fls' -o -name '*.fdb_latexmk' -o -name '*.synctex.gz' \
		-o -name '*.lof' -o -name '*.lot' \) -delete
	@echo "Artefacts removed. PDFs kept; use 'make distclean' to remove those too."

distclean: clean
	@find . -name '*.pdf' -delete; rm -rf $(DIST)
	@echo "All generated output removed."

list:
	@printf "%-52s %s\n" "DOCUMENT" "STATUS"
	@for f in $(TEXFILES); do \
		if [ -f "$${f%.tex}.pdf" ]; then s="built"; else s="-"; fi; \
		printf "%-52s %s\n" "$$f" "$$s"; \
	done

help:
	@sed -n '2,14p' Makefile | sed 's/^# \{0,1\}//'
