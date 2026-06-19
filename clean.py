import pandas as pd
from utils import remove_emojis

df = pd.read_csv("data/posts.csv")

df["Text"] = df["Text"].apply(remove_emojis)

df.to_csv("data/clean_posts.csv", index=False)

print("Clean file created")