# Markdown to PDF Template

A template for converting Markdown to professional PDF documents using Pandoc. Supports chemical formulas, SI units, mathematical equations, figures, tables, and citations.

## Installation

### macOS

1. Install Pandoc
```bash
   brew install pandoc
```

2. Install MacTeX (provides XeLaTeX)
   
   Download from: https://tug.org/mactex/
   
   Or install BasicTeX:
```bash
   brew install basictex
   sudo tlmgr update --self
   sudo tlmgr install collection-fontsrecommended mhchem siunitx
```

3. Make build script executable
```bash
   chmod +x scripts/build.sh
```

### Windows

1. Install Pandoc
   
   Download from: https://pandoc.org/installing.html

2. Install MiKTeX (provides XeLaTeX)
   
   Download from: https://miktex.org/download
   
   During installation, enable "Install missing packages on-the-fly"

### Linux (Ubuntu/Debian)

1. Install Pandoc and TeX Live
```bash
   sudo apt update
   sudo apt install pandoc texlive-xetex texlive-fonts-recommended texlive-latex-extra
```

2. Make build script executable
```bash
   chmod +x scripts/build.sh
```

## Quick Start

1. Edit `metadata.yaml` to change title, authors, institution
2. Edit `paper.md` to write your content
3. Add figures to `figs/` folder
4. Build the PDF:
   - **VS Code**: Press `Ctrl+Shift+B` (Windows/Linux) or `Cmd+Shift+B` (macOS)
   - **Command line (macOS/Linux)**: `./scripts/build.sh`
   - **Command line (Windows)**: `scripts\build.bat`
5. Find PDF in `build/paper.pdf`

## File Structure
```
.
├── paper.md              # Main document content
├── metadata.yaml         # Document settings
├── references.bib        # Bibliography
├── american-chemical-society.csl         # Citation style
├── figs/                 # Figures folder
│   ├── example_plot.pdf
│   ├── reaction_scheme.pdf
│   ├── nmr_1H.pdf
│   └── additional_plot.pdf
├── scripts/
│   ├── build.sh          # Build script (Mac/Linux)
│   └── build.bat         # Build script (Windows)
├── .vscode/
│   └── tasks.json        # VS Code build task
└── build/                # Output folder
    └── paper.pdf
```

## Building in VS Code

The template includes a configured VS Code build task:

- Press `Ctrl+Shift+B` (Windows/Linux) or `Cmd+Shift+B` (macOS)
- Or use Command Palette: "Tasks: Run Build Task"

The PDF will be generated in `build/paper.pdf`.

## Using Figures

### Adding Figures

1. Export figures as PDF (recommended) or PNG
2. Place files in `figs/` folder
3. Reference in `paper.md`:
```markdown
   ![Caption text](figs/your-figure.pdf){width=70%}
```

### Recommended Formats

- **PDF**: Vector graphics, best for plots, diagrams, schematics
- **PNG**: Raster graphics, use 300 dpi minimum for print quality

### Width Control

Adjust size with the width parameter:
```markdown
![Small figure](figs/plot.pdf){width=50%}
![Medium figure](figs/plot.pdf){width=70%}
![Large figure](figs/plot.pdf){width=90%}
```

### Generate Example Figures

Run the included Python script:
```bash
python3 example_plot.py
```

## Citation Styles

### Changing Citation Style

1. Download a CSL file from https://www.zotero.org/styles
2. Save to your project folder
3. Update build script to reference new CSL file:
   
   In `scripts/build.sh` or `scripts/build.bat`, change:
```bash
   --csl=chemistry.csl
```
   to:
```bash
   --csl=your-style.csl
```

### Common Styles

- `apa.csl` - APA Style
- `nature.csl` - Nature
- `science.csl` - Science
- `ieee.csl` - IEEE
- `vancouver.csl` - Vancouver

Download from: https://github.com/citation-style-language/styles

## Managing References

### Using Zotero (Recommended)

1. Install Zotero: https://www.zotero.org/download/
2. Install Better BibTeX plugin: https://retorque.re/zotero-better-bibtex/
3. Export your library as BibTeX to `references.bib`
4. Enable "Keep updated" for automatic sync

### Manual Entry

Edit `references.bib`:
```bibtex
@article{key2025,
  author = {Smith, John},
  title = {Article Title},
  journal = {Journal Name},
  year = {2025},
  volume = {10},
  pages = {1-10}
}
```

Cite in document: `[@key2025]`

## Customization

### Document Settings

Edit `metadata.yaml`:
```yaml
title: "Your Title"
author:
  - Author One
  - Author Two
institute: "Your Institution"
date: "\\today"

fontsize: 12pt
geometry: margin=1in
```

### Available Packages

- **mhchem** - Chemical formulas: `$\ce{H2SO4}$`
- **siunitx** - SI units: `\SI{25}{\celsius}`
- **booktabs** - Professional tables
- **float** - Figure placement control
- **subcaption** - Side-by-side figures
- **xcolor** - Colored text
- **longtable** - Multi-page tables

See `paper.md` for usage examples.

## Troubleshooting

### Command not found errors

Ensure Pandoc and XeLaTeX are installed and in your PATH. Restart terminal after installation.

### Missing LaTeX packages

**Windows (MiKTeX)**: Packages install automatically. If not, use MiKTeX Console.

**Linux/macOS**:
```bash
sudo tlmgr install package-name
```

### Figures not appearing

- Verify files exist in `figs/` folder
- Check file paths (case-sensitive on Linux/macOS)
- Ensure correct syntax: `![caption](figs/file.pdf){width=70%}`

## What's Included

- Chemical formulas and equations (mhchem)
- SI units and number formatting (siunitx)
- Professional tables (booktabs)
- Figures with captions
- Mathematical equations
- Code blocks with syntax highlighting
- Citations and bibliography
- Footnotes and cross-references
- Colored text and links

## Documentation

- Pandoc Manual: https://pandoc.org/MANUAL.html
- Markdown Guide: https://www.markdownguide.org/
- LaTeX Packages: https://www.ctan.org/