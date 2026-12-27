#!/bin/bash

#SBATCH --job-name=astrotools-test
#SBATCH --output=astrotools-%j.out
#SBATCH --error=astrotools-%j.err
#SBATCH --time=00:05:00
#SBATCH --mem=1G
#SBATCH --ntasks=1

echo "Starting astronomical processing example"

python -c "print('Scientific processing job completed')"

echo "Job finished"