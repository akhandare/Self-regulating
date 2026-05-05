import pandas as pd

# -------------------------
# 1️⃣ LOAD JIGSAW (MERGED)
# -------------------------
jigsaw = pd.read_csv(r"C:/Users/Lenovo/OneDrive/Desktop/Self Regultaing bot proj/data/train_full.csv")

print(jigsaw.columns)  # check once

# auto-handle columns
if "toxic" in jigsaw.columns:
    jigsaw["label"] = jigsaw["toxic"]
elif "y" in jigsaw.columns:
    jigsaw["label"] = jigsaw["y"]
else:
    raise Exception("❌ No valid label column found")

# text column fix
if "comment_text" in jigsaw.columns:
    jigsaw = jigsaw[["comment_text", "label"]]
    jigsaw.columns = ["text", "label"]
elif "text" in jigsaw.columns:
    jigsaw = jigsaw[["text", "label"]]

# -------------------------
# 2️⃣ LOAD HATEXPLAIN
# -------------------------

hatexplain = pd.read_csv("data/hatexplain_train.csv")

print(hatexplain.columns)

# handle label column
# convert tokens to text
hatexplain["text"] = hatexplain["post_tokens"].apply(lambda x: " ".join(eval(x)))

# label
hatexplain["label"] = hatexplain["post_label"]

# keep required columns
hatexplain = hatexplain[["text", "label"]]

# -------------------------
# 3️⃣ COMBINE DATASETS
# -------------------------
final = pd.concat([jigsaw, hatexplain])

# -------------------------
# 4️⃣ CLEAN + SHUFFLE
# -------------------------
final = final.dropna()
final = final.sample(frac=1).reset_index(drop=True)

# -------------------------
# 5️⃣ SAVE FINAL DATASET
# -------------------------
final.to_csv("data/final_dataset.csv", index=False)

print("✅ FINAL DATASET CREATED SUCCESSFULLY!")
print("Total samples:", len(final))