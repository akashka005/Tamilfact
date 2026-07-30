import pandas as pd

df = pd.read_csv("final/tamilfact_v2.csv", low_memory=False)

print(f"Total claims: {len(df):,}\n")

print("Quality Score Distribution")
print(df["quality_score"].describe())

print("\nClaim Type Distribution")
print(df["claim_type"].value_counts())

print("\nSource Distribution")
print(df["source"].value_counts())

print(f"\nAverage confidence: {df['confidence'].mean():.3f}")
print(f"Average quality   : {df['quality_score'].mean():.1f}")