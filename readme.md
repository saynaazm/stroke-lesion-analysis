# Ischemic Stroke Lesion Analysis (ISLES 2022)

Analysis of ischemic stroke lesion masks from the ISLES 2022 dataset
(250 patients).

## Features
- Lesion volume and slice-wise lesion area for each patient
- Lesion burden groups based on volume quartiles
- Lesion slice profiles and summary statistics
- Patient search by ID
- Export to CSV and Excel, with figures

## How to run
1. Download the ISLES 2022 dataset (not included) and place it in data/ISLES-2022
2. Install dependencies: pip install -r requirements.txt
3. Run 'python main.py'

## Note
Some masks store lesion voxels as 0.9999999998 instead of 1,
so a threshold of 0.5 is used.