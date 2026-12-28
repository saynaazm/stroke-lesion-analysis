import pandas as pd


def export_tables(results_df, group_summary, top_10_patients, descriptive_stats,
                  relative_position, mean_profile, std_profile, output_path):
    mean_profile_df = pd.DataFrame({
        "Relative Position (%)": relative_position,
        "Mean Lesion Area (mm2)": mean_profile,
        "Standard Deviation (mm2)": std_profile
    })

    results_df.to_csv(output_path / "patient_lesion_results.csv", index=False)

    with pd.ExcelWriter(output_path / "stroke_lesion_analysis.xlsx") as writer:
        results_df.to_excel(writer, sheet_name="Patient Results", index=False)
        group_summary.to_excel(writer, sheet_name="Group Summary")
        top_10_patients.to_excel(writer, sheet_name="Top 10 Patients", index=False)
        descriptive_stats.to_excel(writer, sheet_name="Descriptive Statistics")
        mean_profile_df.to_excel(writer, sheet_name="Mean Slice Profile", index=False)

    print("Results saved")


def write_report(results_df, errors, group_summary, output_path):
    report_path = output_path / "stroke_lesion_report.txt"

    with open(report_path, "w", encoding="utf-8") as file:

        file.write("ISCHEMIC STROKE LESION ANALYSIS REPORT\n")
        file.write("=" * 45 + "\n\n")

        file.write(f"Patients processed: {len(results_df)}\n")
        file.write(f"Processing errors: {len(errors)}\n\n")

        file.write("LESION VOLUME STATISTICS\n")
        file.write("-" * 30 + "\n")

        file.write(
            f"Mean volume: {results_df['Lesion Volume (mL)'].mean():.2f} mL\n"
        )

        file.write(
            f"Median volume: {results_df['Lesion Volume (mL)'].median():.2f} mL\n"
        )

        file.write(
            f"Maximum volume: {results_df['Lesion Volume (mL)'].max():.2f} mL\n"
        )

        file.write(
            f"Minimum volume: {results_df['Lesion Volume (mL)'].min():.2f} mL\n"
        )

        file.write("\nLESION BURDEN GROUPS\n")
        file.write("-" * 30 + "\n")

        file.write(group_summary.to_string())

    print("Final report saved:", report_path)