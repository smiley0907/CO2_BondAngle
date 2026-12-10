import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


print("=" * 60)
print("CO2 FINAL RESULTS AND CARBON ACTIVATION")
print("=" * 60)


final_df = pd.DataFrame({

    "Angle (deg)": [
        180,
        170,
        160,
        150,
        140
    ],

    "HF Energy (Ha)": [
        -185.064696,
        -185.062391,
        -185.055159,
        -185.042015,
        -185.021188
    ],

    "HOMO": [
        -0.393979,
        -0.393741,
        -0.392822,
        -0.390611,
        -0.386069
    ],

    "LUMO": [
        0.329778,
        0.317213,
        0.288057,
        0.253799,
        0.219795
    ],

    "Gap": [
        0.723757,
        0.710954,
        0.680879,
        0.644410,
        0.605863
    ],

    "CAS4 Energy": [
        -4.722761,
        -4.722547,
        -4.725438,
        -4.733377,
        -4.744777
    ]
})


reference_gap = final_df["Gap"].iloc[0]

final_df["Gap Reduction (%)"] = (
    (reference_gap - final_df["Gap"])
    / reference_gap
) * 100


correlation = np.corrcoef(
    final_df["Angle (deg)"],
    final_df["Gap"]
)[0, 1]


print("\nFINAL RESULTS")
print("---------------------------")
print(final_df)

print("\nCorrelation Coefficient")
print("---------------------------")
print(correlation)


gap_reduction = (
    final_df["Gap Reduction (%)"]
    .iloc[-1]
)

print("\nMaximum Gap Reduction (%)")
print("---------------------------")
print(gap_reduction)


summary_df = pd.DataFrame({

    "Metric": [

        "HF Energy Trend",

        "HOMO-LUMO Gap Trend",

        "Correlation",

        "Maximum Gap Reduction",

        "CAS(4e,4o) Qubits",

        "CAS(6e,6o) Qubits",

        "VQE Error"

    ],

    "Result": [

        "Angle Dependent",

        "Monotonic Reduction",

        correlation,

        f"{gap_reduction:.2f}%",

        "8",

        "12",

        "0.044148 Ha"

    ]
})

print("\nSUMMARY")
print("---------------------------")
print(summary_df)


# -----------------------------------------------------
# HF ENERGY PLOT
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    final_df["Angle (deg)"],
    final_df["HF Energy (Ha)"],
    marker="o",
    linewidth=2
)

plt.xlabel(
    "O-C-O Bond Angle (Degrees)"
)

plt.ylabel(
    "HF Energy (Hartree)"
)

plt.title(
    "HF Energy vs Bond Angle"
)

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "HF_Energy_vs_BondAngle.png",
    dpi=300
)

plt.show()


# -----------------------------------------------------
# HOMO LUMO GAP PLOT
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    final_df["Angle (deg)"],
    final_df["Gap"],
    marker="o",
    linewidth=2,
    color="red"
)

plt.xlabel(
    "O-C-O Bond Angle (Degrees)"
)

plt.ylabel(
    "HOMO-LUMO Gap (Hartree)"
)

plt.title(
    "Bond Angle Driven HOMO-LUMO Gap Variation"
)

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "HOMO_LUMO_Gap.png",
    dpi=300
)

plt.show()


# -----------------------------------------------------
# GAP REDUCTION
# -----------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    final_df["Angle (deg)"],
    final_df["Gap Reduction (%)"],
    marker="o",
    linewidth=2,
    color="green"
)

plt.xlabel(
    "O-C-O Bond Angle (Degrees)"
)

plt.ylabel(
    "Gap Reduction (%)"
)

plt.title(
    "Gap Reduction During CO2 Bond Angle Deformation"
)

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "Gap_Reduction.png",
    dpi=300
)

plt.show()


# -----------------------------------------------------
# EXPORT TABLES
# -----------------------------------------------------

final_df.to_csv(
    "CO2_Final_Results.csv",
    index=False
)

summary_df.to_csv(
    "CO2_Summary.csv",
    index=False
)

print("\nFILES GENERATED")
print("---------------------------")

print("CO2_Final_Results.csv")

print("CO2_Summary.csv")

print("HF_Energy_vs_BondAngle.png")

print("HOMO_LUMO_Gap.png")

print("Gap_Reduction.png")
