from src.data import get_dataset_path
from src.analysis import StrokeLesionAnalyzer, add_burden_groups
from src.plots import plot_patient_profile, plot_mean_profile, plot_volume_charts
from src.export import export_tables, write_report


def main():
    dataset_path = get_dataset_path()
    patient_folders = sorted(dataset_path.glob("sub-strokecase*"))

    analyzer = StrokeLesionAnalyzer(dataset_path)
    results_df, errors, all_slice_profiles = analyzer.analyze_dataset(
        patient_folders
    )

    print("Successfully processed:", len(results_df))
    print("Patients with errors:", len(errors))

    results_df = add_burden_groups(results_df)

    group_summary = results_df.groupby(
        "Lesion Burden Group",
        observed=False
    )["Lesion Volume (mL)"].agg(
        ["count", "mean", "median", "min", "max", "std"]
    )

    top_10_patients = results_df.nlargest(
        10,
        "Lesion Volume (mL)"
    )[
        ["Patient ID", "Lesion Volume (mL)", "Total Lesion Voxels"]
    ]

    descriptive_stats = results_df[
        ["Lesion Volume (mL)", "Lesion Volume (mm3)",
         "Total Lesion Voxels", "Number of Slices",
         "Largest Slice Area (mm2)"]
    ].describe().T

    output_path = dataset_path / "results"
    output_path.mkdir(exist_ok=True)

    patient_id = "sub-strokecase0023"
    patient = analyzer.find_patient(patient_id, results_df)
    print(patient if patient is not None else "Patient not found.")

    plot_patient_profile(patient_id, all_slice_profiles[patient_id])
    relative_position, mean_profile, std_profile = plot_mean_profile(
        all_slice_profiles
    )
    export_tables(results_df, group_summary, top_10_patients, descriptive_stats,
                  relative_position, mean_profile, std_profile, output_path)
    plot_volume_charts(results_df, output_path)
    write_report(results_df, errors, group_summary, output_path)


if __name__ == "__main__":
    main()