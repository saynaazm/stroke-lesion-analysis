from pathlib import Path
import numpy as np
import pandas as pd

from src.data import load_mask


def calculate_lesion_volume(mask_image):

    mask_data = mask_image.get_fdata()

    lesion_voxels = np.sum(mask_data > 0.5)

    voxel_volume = abs(np.linalg.det(mask_image.affine[:3, :3]))

    volume_mm3 = lesion_voxels * voxel_volume

    volume_ml = volume_mm3 / 1000

    return volume_mm3, volume_ml


def validate_mask(mask_image):
    data = mask_image.get_fdata()
    if data.ndim != 3:
        raise ValueError(f"Expected a 3D mask, got {data.ndim}D")
    if not np.isfinite(data).all():
        raise ValueError("Mask contains NaN or infinite values")
    if not (np.isclose(data, 0) | np.isclose(data, 1)).all():
        raise ValueError("Mask is not binary")


def calculate_slice_areas_vectorized(mask_image, slice_axis=2):
    data = mask_image.get_fdata()
    a, b = [i for i in range(3) if i != slice_axis]
    voxel_area = np.linalg.norm(np.cross(
        mask_image.affine[:3, a], mask_image.affine[:3, b]))
    slice_voxels = np.sum(data > 0.5, axis=(a, b))
    return slice_voxels * voxel_area, slice_voxels


def analyze_patient(mask_image):
    validate_mask(mask_image)

    volume_mm3, volume_ml = calculate_lesion_volume(mask_image)

    slice_areas, slice_voxels = calculate_slice_areas_vectorized(mask_image)

    largest_slice_index = np.argmax(slice_areas)

    results = {
        "Total Lesion Voxels": int(np.sum(slice_voxels)),
        "Lesion Volume (mm3)": volume_mm3,
        "Lesion Volume (mL)": volume_ml,
        "Number of Slices": len(slice_areas),
        "Largest Slice Number": largest_slice_index + 1,
        "Largest Slice Area (mm2)": slice_areas[largest_slice_index]
    }

    return results, slice_areas


class StrokeLesionAnalyzer:

    def __init__(self, dataset_path):
        self.dataset_path = Path(dataset_path)

    def analyze_mask(self, mask_image):
        return analyze_patient(mask_image)

    def find_patient(self, patient_id, dataframe):
        patient = dataframe[
            dataframe["Patient ID"] == patient_id
        ]

        if patient.empty:
            return None

        return patient.iloc[0]

    def analyze_dataset(self, patient_folders):
        all_results = []
        errors = []
        all_slice_profiles = {}

        for patient_folder in patient_folders:
            patient_id = patient_folder.name

            try:
                mask_image = load_mask(self.dataset_path, patient_id)

                patient_results, slice_areas = self.analyze_mask(mask_image)

                patient_results["Patient ID"] = patient_id
                all_results.append(patient_results)

                all_slice_profiles[patient_id] = slice_areas

            except Exception as error:
                errors.append({
                    "Patient ID": patient_id,
                    "Error": str(error)
                })

        return pd.DataFrame(all_results), errors, all_slice_profiles


def add_burden_groups(results_df):
    q1 = results_df["Lesion Volume (mL)"].quantile(0.25)
    q2 = results_df["Lesion Volume (mL)"].quantile(0.50)
    q3 = results_df["Lesion Volume (mL)"].quantile(0.75)

    results_df["Lesion Burden Group"] = pd.cut(
        results_df["Lesion Volume (mL)"],
        bins=[-np.inf, q1, q2, q3, np.inf],
        labels=[
            "Q1 - Lowest",
            "Q2 - Low-Medium",
            "Q3 - Medium-High",
            "Q4 - Highest"
        ]
    )

    return results_df