import numpy as np
import matplotlib.pyplot as plt


def plot_patient_profile(patient_id, slice_areas):
    plt.figure(figsize=(10, 5))
    plt.plot(range(1, len(slice_areas) + 1), slice_areas)

    plt.xlabel("Slice Number")
    plt.ylabel("Lesion Area (mm²)")
    plt.title(f"Lesion Slice Profile - {patient_id}")

    plt.grid(True)
    plt.show()


def plot_mean_profile(all_slice_profiles):
    normalized_profiles = []

    for patient_id, slice_areas in all_slice_profiles.items():

        normalized_profile = np.interp(
            np.linspace(0, 1, 100),
            np.linspace(0, 1, len(slice_areas)),
            slice_areas
        )

        normalized_profiles.append(normalized_profile)

    profiles_array = np.array(normalized_profiles)

    mean_profile = np.mean(profiles_array, axis=0)

    std_profile = np.std(profiles_array, axis=0)

    relative_position = np.linspace(0, 100, 100)

    plt.figure(figsize=(10, 5))

    plt.plot(
        relative_position,
        mean_profile,
        label="Mean Lesion Area"
    )

    plt.fill_between(
        relative_position,
        mean_profile - std_profile,
        mean_profile + std_profile,
        alpha=0.2,
        label="Mean ± SD"
    )

    plt.xlabel("Relative Slice Position (%)")
    plt.ylabel("Lesion Area (mm²)")
    plt.title("Mean Lesion Slice Profile - 250 Patients")

    plt.legend()
    plt.grid(True)
    plt.show()

    return relative_position, mean_profile, std_profile


def plot_volume_charts(results_df, output_path):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    axes[0].hist(results_df["Lesion Volume (mL)"], bins=30)
    axes[0].set_title("Lesion Volume Distribution")
    axes[0].set_xlabel("Lesion Volume (mL)")
    axes[0].set_ylabel("Number of Patients")

    results_df.boxplot(
        column="Lesion Volume (mL)",
        by="Lesion Burden Group",
        ax=axes[1]
    )

    axes[1].set_title("Lesion Volume by Burden Group")
    axes[1].set_xlabel("Lesion Burden Group")
    axes[1].set_ylabel("Lesion Volume (mL)")

    plt.suptitle("")
    plt.tight_layout()

    fig.savefig(
        output_path / "stroke_lesion_charts.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()