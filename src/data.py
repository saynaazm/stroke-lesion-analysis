from pathlib import Path
import nibabel as nib


def get_dataset_path():
    dataset_path = Path("data/ISLES-2022")
    if not dataset_path.exists():
        dataset_path = Path.home() / "Downloads" / "ISLES-2022" / "ISLES-2022"

    return dataset_path


def load_mask(dataset_path, patient_id):
    mask_path = (
        dataset_path
        / "derivatives"
        / patient_id
        / "ses-0001"
        / f"{patient_id}_ses-0001_msk.nii.gz"
    )

    return nib.load(str(mask_path))