#!/usr/bin/env python3
"""
Simple version - randomly sample file pairs
"""

import os
import random
import shutil
from pathlib import Path
import sys

def sample_file_pairs(source_dir, dest_dir, n_pairs):
    source_path = Path(source_dir)
    dest_path = Path(dest_dir)

    # Find all file pairs
    pbqp_files = list(source_path.rglob("*.pbqpgraph"))
    file_pairs = []

    for pbqp_file in pbqp_files:
        base_name = pbqp_file.stem  # Remove extension
        solution_file = pbqp_file.with_suffix('.solution')

        if solution_file.exists():
            file_pairs.append((pbqp_file, solution_file))
        else:
            raise ValueError(f"There is no solution for {base_name}")
    
    print(f"Found {len(file_pairs)} complete file pairs")
    
    if not file_pairs:
        print("No file pairs found!")
        return
    
    # Sample randomly
    if n_pairs > len(file_pairs):
        n_pairs = len(file_pairs)
        print(f"Warning: Only {n_pairs} pairs available")
    
    sampled_pairs = random.sample(file_pairs, n_pairs)
    
    # Create destination
    dest_path.mkdir(parents=True, exist_ok=True)
    
    # Copy files
    error_count = 0
    for i, (pbqp_file, solution_file) in enumerate(sampled_pairs, 1):
        dest_pbqp = dest_path / f"{i:03d}_{pbqp_file.name}"
        dest_solution = dest_path / f"{i:03d}_{solution_file.name}"
        
        try:
            shutil.copy2(pbqp_file, dest_pbqp)
            shutil.copy2(solution_file, dest_solution)
            
            print(f"Copied: {pbqp_file.name} + {solution_file.name}")
        except OSError as e:
            if e.errno == 36:  # File name too long
                print(f"Skipping file with too long name: {pbqp_file}")
                error_count += 1
            else:
                raise
    print(f"\nSuccessfully copied {n_pairs} file pairs to {dest_dir}")
    print(f"  Errors: {error_count} files")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python sample_files.py <source_dir> <dest_dir> <num_pairs>")
        sys.exit(1)
    
    source_dir = sys.argv[1]
    dest_dir = sys.argv[2]
    
    try:
        num_pairs = int(sys.argv[3])
    except ValueError:
        print("Error: num_pairs must be an integer")
        sys.exit(1)
    
    if not os.path.exists(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist!")
        sys.exit(1)
    
    sample_file_pairs(source_dir, dest_dir, num_pairs)