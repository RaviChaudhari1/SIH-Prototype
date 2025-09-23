import pandas as pd
import os

# ---- Load internships from CSV ----
internships = pd.read_csv("internships.csv")

# ---- File to save results ----
results_file = "results.csv"

# Create results file if not exists
if not os.path.exists(results_file):
    pd.DataFrame(columns=["Candidate", "Internship Role", "Company", "Location", "Matches"]).to_csv(results_file, index=False)

while True:
    # ---- Candidate Input ----
    name = input("\nEnter candidate name: ")
    skills = input("Enter candidate skill: ")
    cand_skills = skills.lower().split(",")

    # ---- Matching Logic ----
    eligible_internships = []

    for _, intern in internships.iterrows():
        intern_reqs = str(intern["requirements"]).lower().split(",")

        count = 0
        for skill in cand_skills:
            if skill.strip() in [r.strip() for r in intern_reqs]:
                count += 1

        if count > 0:  # candidate is eligible for this internship
            eligible_internships.append({
                "Candidate": name,
                "Internship Role": intern["role"],
                "Company": intern["company"],
                "Location": intern["location"],
                "Matches": count
            })

    # ---- Sort eligible internships by Matches (highest first) ----
    if eligible_internships:
        df = pd.DataFrame(eligible_internships)
        df = df.sort_values(by="Matches", ascending=False)
        
        # ---- Show Results ----
        print("\n===== Eligible Internships =====")
        print(df.to_string(index=False))

        # ---- Save all results to CSV ----
        df.to_csv(results_file, mode="a", header=False, index=False)
        print(f"\n✅ Results saved to {results_file}")
    else:
        print("\n❌ No matching internships found for this candidate.")

    # ---- Continue or Exit ----
    choice = input("\nDo you want to continue? (yes/no): ").strip().lower()
    if choice != "yes":
        print("\n===== Final Results Table =====\n")
        final_df = pd.read_csv(results_file)
        final_df = final_df.sort_values(by="Matches", ascending=False)
        print(final_df.to_string(index=False))
        print("\nExiting... Goodbye!")
        break
