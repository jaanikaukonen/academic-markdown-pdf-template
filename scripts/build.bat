@echo off
IF NOT EXIST build (
    mkdir build
)

pandoc paper.md ^
  --metadata-file=metadata.yaml ^
  --citeproc ^
  --bibliography=references.bib ^
  --csl=american-chemical-society.csl ^
  --pdf-engine=xelatex ^
  -o build\paper.pdf

echo PDF built successfully: build\paper.pdf