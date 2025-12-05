# Name: Naina Dhingra
# Roll no: 2501840022
# 5 December 2025
# Capstone Project – Electricity Use Summary

'''
1. Load electricity data from CSV files
2. View usage analysis
3. Plot usage trend
4. Export results
5. Exit
'''

import csv
import pandas as pd
import matplotlib.pyplot as plt

df_all = pd.DataFrame()
analysis_results = {}
monthly_totals = {}

print("----------------------------------------\nWelcome to the Electricity Use Dashboard\n----------------------------------------")

def load_csv_files():
    global df_all
    df_list = []

    print("\nEnter 2–3 CSV filenames (example: data_jan.csv)")
    print("Press Enter to stop.\n")

    for i in range(3):
        name = input(f"Enter CSV file {i+1}: ").strip()
        if name == "":
            break

        try:
            df = pd.read_csv(name)
            df_list.append(df)
            print(f"Loaded: {name}")
        except FileNotFoundError:
            print(f"File not found: {name}")

    if len(df_list) == 0:
        print("No valid files loaded.")
        return

    df_all = pd.concat(df_list, ignore_index=True)
    print("\nAll files combined successfully!\n")

def analyze_usage():
    global df_all, analysis_results, monthly_totals

    if df_all.empty:
        print("Load data first.")
        return

    df_all['Date'] = pd.to_datetime(df_all['Date'])

    total = df_all['Units'].sum()
    min_u = df_all['Units'].min()
    max_u = df_all['Units'].max()
    avg_u = df_all['Units'].mean()

    monthly_totals = (
        df_all.groupby(df_all['Date'].dt.to_period('M'))['Units']
        .sum()
        .to_dict()
    )

    analysis_results = {
        "total": total,
        "min": min_u,
        "max": max_u,
        "avg": avg_u
    }

    print("\n---- ANALYSIS ----")
    print(f"Total Usage: {total}")
    print(f"Min: {min_u}")
    print(f"Max: {max_u}")
    print(f"Average: {avg_u:.2f}")
    print("\nMonth-wise Totals:")
    for m, val in monthly_totals.items():
        print(m, ":", val)
    print("------------------\n")

def plot_usage():
    if df_all.empty:
        print("Load data first.")
        return

    plt.plot(df_all['Date'], df_all['Units'])
    plt.xlabel("Date")
    plt.ylabel("Units")
    plt.title("Electricity Usage Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("usage_plot.png")
    plt.show()

    print("Plot saved as usage_plot.png\n")

def export_results():
    if df_all.empty:
        print("Load data first.")
        return

    df_all.to_csv("electricity_summary_output.csv", index=False)

    with open("analysis_summary.txt", "w") as f:
        f.write("Electricity Summary Report\n")
        f.write("--------------------------\n")
        f.write(f"Total: {analysis_results['total']}\n")
        f.write(f"Min: {analysis_results['min']}\n")
        f.write(f"Max: {analysis_results['max']}\n")
        f.write(f"Average: {analysis_results['avg']:.2f}\n\n")
        f.write("Monthly Totals:\n")
        for m, v in monthly_totals.items():
            f.write(f"{m}: {v}\n")

    print("Exported CSV + summary file\n")

def main_menu():
    while True:
        print("\n===== DASHBOARD =====")
        print("1. Load Data")
        print("2. View Analysis")
        print("3. Plot Graph")
        print("4. Export Results")
        print("5. Exit")
        print("=====================")

        choice = input("Choose (1–5): ")

        if choice == "1":
            load_csv_files()
        elif choice == "2":
            analyze_usage()
        elif choice == "3":
            plot_usage()
        elif choice == "4":
            export_results()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

main_menu()
