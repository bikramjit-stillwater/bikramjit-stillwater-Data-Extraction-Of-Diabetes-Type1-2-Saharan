import pandas as pd

# Load your main CSV
df = pd.read_csv("/home/bikramjit/sdt/allout.csv")

# --- TYPE 1 ---
type1 = df[df["transcript"].str.contains("type 1", case=False, na=False)]

# --- TYPE 2 ---
type2 = df[df["transcript"].str.contains("type 2", case=False, na=False)]

# --- PATIENT TESTIMONIALS ---
testimonial_keywords = [
    "i was diagnosed",
    "my diabetes",
    "i reversed",
    "my blood sugar",
    "my insulin",
    "my hb",
    "after coming here",
    "my medication",
    "i had diabetes",
    "i reduced"
]

testimonials = df[df["transcript"].str.contains("|".join(testimonial_keywords), case=False, na=False)]

# Save files
type1.to_csv("/home/bikramjit/sdt/type1_diabetes.csv", index=False)
type2.to_csv("/home/bikramjit/sdt/type2_diabetes.csv", index=False)
testimonials.to_csv("/home/bikramjit/sdt/patient_testimonials.csv", index=False)

print("Files created successfully:")
print("/home/bikramjit/sdt/type1_diabetes.csv")
print("/home/bikramjit/sdt/type2_diabetes.csv")
print("/home/bikramjit/sdt/patient_testimonials.csv")

print("Counts:")
print("Type 1:", len(type1))
print("Type 2:", len(type2))
print("Testimonials:", len(testimonials))