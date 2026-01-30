# Paper Sampling Script

## Overview
This script randomly samples papers from your Raw_Dataset directory with **uniform distribution** across years and conferences. It copies the selected papers and slides to a new directory with standardized naming.

## Features
- ✅ Uniform sampling across all years and conferences
- ✅ Automatically detects new conferences when added
- ✅ Handles different PDF naming conventions
- ✅ Creates organized output structure
- ✅ Standardized naming: `Paper{N}_{Conference}_{Year}_{PaperName}.pdf`
- ✅ Provides detailed sampling summary

## Requirements
- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Usage

### Basic Usage
Run the script from the directory containing `Raw_Dataset`:

```bash
python sample_papers.py
```

### Customize Number of Samples
Edit the `N_SAMPLES` variable in the script (line 204):

```python
N_SAMPLES = 20  # Change this number
```

Or modify the script to accept command-line arguments:

```bash
python sample_papers.py --samples 50
```

### Set Random Seed (Optional)
For reproducible sampling, uncomment line 207 in the script:

```python
random.seed(42)  # Uncomment this line
```

## Output Structure
```
Sampled_Papers/
├── Papers/
│   ├── Paper1_NeurIPS_2023_QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf
│   ├── Paper2_ICLR_2024_MetaGPT_Meta_Programming_for_A_Multi-Agent_Collaborative_Framework.pdf
│   └── ...
└── Slides/
    ├── Slide1_NeurIPS_2023_QLoRA_Efficient_Finetuning_of_Quantized_LLMs.pdf
    ├── Slide2_ICLR_2024_MetaGPT_Meta_Programming_for_A_Multi-Agent_Collaborative_Framework.pdf
    └── ...
```

## How Uniform Sampling Works
The script uses **stratified random sampling**:

1. **Identifies all strata**: Each year-conference combination is a stratum
2. **Distributes samples uniformly**: Total samples are divided equally across all strata
3. **Random selection within strata**: Papers are randomly selected from each stratum
4. **Shuffles final result**: Ensures mixed order in output

### Example:
If you have:
- 2023/NeurIPS (14 papers)
- 2024/ICLR (12 papers)
- 2024/NeurIPS (10 papers)
- 2025/ICLR (50 papers)
- 2025/ICML (10 papers)
- 2025/NeurIPS (9 papers)

And request 30 samples:
- Each stratum gets: 30 ÷ 6 = 5 papers
- Result: 5 papers from each conference-year combination

## Adding New Conferences
The script automatically detects new conferences! Just add them to your Raw_Dataset:

```
Raw_Dataset/
├── 2023/
│   ├── NeurIPS/
│   └── CVPR/          # New conference - automatically detected!
├── 2024/
│   ├── ICLR/
│   ├── NeurIPS/
│   └── ICML/          # New conference - automatically detected!
```

## Sample Output

```
============================================================
PAPER SAMPLING SCRIPT
============================================================

Base directory: Raw_Dataset
Output directory: Sampled_Papers
Number of samples: 20

Scanning for papers...
Performing uniform sampling across years and conferences...

============================================================
SAMPLING SUMMARY
============================================================

Total papers available: 105
Total papers sampled: 20

Samples by Year:
  2023: 3 papers
  2024: 7 papers
  2025: 10 papers

Samples by Conference:
  ICLR: 9 papers
  ICML: 2 papers
  NeurIPS: 9 papers
============================================================

Copying 20 papers...

✓ Copied paper 1: NeurIPS/2023/QLoRA_Efficient_Finetuning_of_Quantized_LLMs
✓ Copied paper 2: ICLR/2024/MetaGPT_Meta_Programming_for_A_Multi-Agent_Collaborative_Framework
...

============================================================
Sampling complete!
Papers saved to: Sampled_Papers/Papers
Slides saved to: Sampled_Papers/Slides
============================================================
```

## Troubleshooting

### "Error: Base directory 'Raw_Dataset' not found!"
Make sure you run the script from the correct directory:
```bash
cd ~/Benchmark  # or wherever your Raw_Dataset is located
python sample_papers.py
```

### Missing PDFs
The script handles different naming conventions and will warn you if PDFs are missing:
```
✗ Warning: Paper PDF not found for [paper_name]
  Warning: Slide PDF not found for [paper_name]
```

### Sampling more papers than available
The script automatically limits samples per stratum to available papers.

## Customization

### Change Base Directory
Modify line 201:
```python
BASE_DIR = "Raw_Dataset"  # Change to your directory
```

### Change Output Directory
Modify line 202:
```python
OUTPUT_DIR = "Sampled_Papers"  # Change to your preferred name
```

### Command-Line Arguments (Advanced)
Add argument parsing at the beginning of `main()`:

```python
import argparse

def main():
    parser = argparse.ArgumentParser(description='Sample papers uniformly')
    parser.add_argument('--samples', type=int, default=20, help='Number of papers to sample')
    parser.add_argument('--output', type=str, default='Sampled_Papers', help='Output directory')
    parser.add_argument('--seed', type=int, help='Random seed for reproducibility')
    
    args = parser.parse_args()
    
    if args.seed:
        random.seed(args.seed)
    
    N_SAMPLES = args.samples
    OUTPUT_DIR = args.output
    # ... rest of the code
```

Then run:
```bash
python sample_papers.py --samples 50 --output My_Sample --seed 42
```

## License
Free to use and modify for your research purposes.
