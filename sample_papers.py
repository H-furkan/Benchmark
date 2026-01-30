#!/usr/bin/env python3
"""
Random Paper Sampler
Uniformly samples papers across years and conferences from Raw_Dataset directory.
"""

import os
import shutil
import random
from pathlib import Path
from collections import defaultdict


def get_all_papers(base_dir):
    """
    Scan the Raw_Dataset directory and collect all papers organized by year and conference.
    
    Returns:
        dict: {year: {conference: [paper_folders]}}
    """
    papers_by_year_conf = defaultdict(lambda: defaultdict(list))
    
    base_path = Path(base_dir)
    
    # Iterate through years
    for year_dir in sorted(base_path.iterdir()):
        if not year_dir.is_dir():
            continue
            
        year = year_dir.name
        
        # Iterate through conferences
        for conf_dir in year_dir.iterdir():
            if not conf_dir.is_dir():
                continue
                
            conference = conf_dir.name
            
            # Iterate through paper folders
            for paper_dir in conf_dir.iterdir():
                if not paper_dir.is_dir():
                    continue
                
                # Check if both paper.pdf and slide.pdf exist
                paper_pdf = paper_dir / "paper.pdf"
                slide_pdf = paper_dir / "slide.pdf"
                
                # Also check for alternative naming (like 2408.11039v1.pdf)
                pdf_files = list(paper_dir.glob("*.pdf"))
                
                if len(pdf_files) >= 2 or (paper_pdf.exists() and slide_pdf.exists()):
                    papers_by_year_conf[year][conference].append(paper_dir)
    
    return papers_by_year_conf


def stratified_sample(papers_by_year_conf, n_samples):
    """
    Perform stratified random sampling uniformly across years and conferences.
    
    Args:
        papers_by_year_conf: Dictionary of papers organized by year and conference
        n_samples: Total number of papers to sample
    
    Returns:
        list: Selected paper folders
    """
    # Calculate total number of year-conference combinations
    strata = []
    for year, conferences in papers_by_year_conf.items():
        for conference, papers in conferences.items():
            if papers:  # Only include if there are papers
                strata.append((year, conference, papers))
    
    if not strata:
        print("No papers found!")
        return []
    
    n_strata = len(strata)
    
    # Calculate samples per stratum (uniform distribution)
    samples_per_stratum = n_samples // n_strata
    remainder = n_samples % n_strata
    
    selected_papers = []
    
    # Sample from each stratum
    for i, (year, conference, papers) in enumerate(strata):
        # Add one extra sample to first 'remainder' strata to distribute the remainder
        stratum_samples = samples_per_stratum + (1 if i < remainder else 0)
        
        # Don't sample more than available
        stratum_samples = min(stratum_samples, len(papers))
        
        # Random sample from this stratum
        sampled = random.sample(papers, stratum_samples)
        selected_papers.extend([(year, conference, paper) for paper in sampled])
    
    # Shuffle the final list to mix years and conferences
    random.shuffle(selected_papers)
    
    return selected_papers


def copy_papers_and_slides(selected_papers, output_dir):
    """
    Copy selected papers and slides to output directory with proper naming.
    
    Args:
        selected_papers: List of (year, conference, paper_folder) tuples
        output_dir: Output directory path
    """
    output_path = Path(output_dir)
    papers_dir = output_path / "Papers"
    slides_dir = output_path / "Slides"
    
    # Create output directories
    papers_dir.mkdir(parents=True, exist_ok=True)
    slides_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\nCopying {len(selected_papers)} papers...\n")
    
    for idx, (year, conference, paper_folder) in enumerate(selected_papers, 1):
        paper_name = paper_folder.name
        
        # Find PDF files in the paper folder
        pdf_files = list(paper_folder.glob("*.pdf"))
        
        # Try to identify paper and slide PDFs
        paper_pdf = paper_folder / "paper.pdf"
        slide_pdf = paper_folder / "slide.pdf"
        
        # Handle alternative naming
        if not paper_pdf.exists() and pdf_files:
            # Look for file that's not slide.pdf
            for pdf in pdf_files:
                if pdf.name != "slide.pdf":
                    paper_pdf = pdf
                    break
        
        if not slide_pdf.exists() and pdf_files:
            # Look for slide.pdf or second PDF
            for pdf in pdf_files:
                if pdf.name == "slide.pdf" or pdf != paper_pdf:
                    slide_pdf = pdf
                    break
        
        # Create output filenames
        paper_output = f"Paper{idx}_{conference}_{year}_{paper_name}.pdf"
        slide_output = f"Slide{idx}_{conference}_{year}_{paper_name}.pdf"
        
        # Copy files
        try:
            if paper_pdf.exists():
                shutil.copy2(paper_pdf, papers_dir / paper_output)
                print(f"✓ Copied paper {idx}: {conference}/{year}/{paper_name}")
            else:
                print(f"✗ Warning: Paper PDF not found for {paper_name}")
            
            if slide_pdf.exists():
                shutil.copy2(slide_pdf, slides_dir / slide_output)
            else:
                print(f"  Warning: Slide PDF not found for {paper_name}")
                
        except Exception as e:
            print(f"✗ Error copying {paper_name}: {e}")
    
    print(f"\n{'='*60}")
    print(f"Sampling complete!")
    print(f"Papers saved to: {papers_dir}")
    print(f"Slides saved to: {slides_dir}")
    print(f"{'='*60}")


def print_sampling_summary(papers_by_year_conf, selected_papers):
    """Print summary of the sampling process."""
    print("\n" + "="*60)
    print("SAMPLING SUMMARY")
    print("="*60)
    
    # Count total papers
    total_papers = sum(
        len(papers) 
        for conferences in papers_by_year_conf.values() 
        for papers in conferences.values()
    )
    
    print(f"\nTotal papers available: {total_papers}")
    print(f"Total papers sampled: {len(selected_papers)}")
    
    # Count by year
    year_counts = defaultdict(int)
    conf_counts = defaultdict(int)
    
    for year, conference, _ in selected_papers:
        year_counts[year] += 1
        conf_counts[conference] += 1
    
    print("\nSamples by Year:")
    for year in sorted(year_counts.keys()):
        print(f"  {year}: {year_counts[year]} papers")
    
    print("\nSamples by Conference:")
    for conf in sorted(conf_counts.keys()):
        print(f"  {conf}: {conf_counts[conf]} papers")
    
    print("="*60 + "\n")


def main():
    """Main function to run the sampling process."""
    # Configuration
    BASE_DIR = "Raw_Dataset"
    OUTPUT_DIR = "Sampled_Papers"
    N_SAMPLES = 20  # Change this to sample more or fewer papers
    
    # Set random seed for reproducibility (optional - comment out for true randomness)
    # random.seed(42)
    
    print("="*60)
    print("PAPER SAMPLING SCRIPT")
    print("="*60)
    print(f"\nBase directory: {BASE_DIR}")
    print(f"Output directory: {OUTPUT_DIR}")
    print(f"Number of samples: {N_SAMPLES}")
    
    # Check if base directory exists
    if not os.path.exists(BASE_DIR):
        print(f"\nError: Base directory '{BASE_DIR}' not found!")
        print("Please run this script from the directory containing 'Raw_Dataset'")
        return
    
    # Get all papers
    print("\nScanning for papers...")
    papers_by_year_conf = get_all_papers(BASE_DIR)
    
    if not papers_by_year_conf:
        print("No papers found in the dataset!")
        return
    
    # Perform stratified sampling
    print("Performing uniform sampling across years and conferences...")
    selected_papers = stratified_sample(papers_by_year_conf, N_SAMPLES)
    
    # Print summary
    print_sampling_summary(papers_by_year_conf, selected_papers)
    
    # Copy files
    copy_papers_and_slides(selected_papers, OUTPUT_DIR)


if __name__ == "__main__":
    main()
