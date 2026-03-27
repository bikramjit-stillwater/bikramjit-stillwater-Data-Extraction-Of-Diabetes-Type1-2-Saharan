import pandas as pd

df = pd.read_csv("/home/bikramjit/sdt/allout.csv")

diabetes_keywords = [
    "diabetes",
    "blood sugar",
    "insulin",
    "hba1c"
]

testimonial_keywords = [
    "i was diagnosed",
    "i had diabetes",
    "my diabetes",
    "i reversed",
    "my blood sugar",
    "my insulin",
    "my medication",
    "i reduced",
]

diabetes_testimonials = df[
    df["transcript"].str.contains("|".join(diabetes_keywords), case=False, na=False) &
    df["transcript"].str.contains("|".join(testimonial_keywords), case=False, na=False)
]

diabetes_testimonials.to_csv(
    "/home/bikramjit/sdt/diabetes_testimonials_only.csv",
    index=False
)

print("Total diabetes testimonials:", len(diabetes_testimonials))