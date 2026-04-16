import os
import pandas as pd

base_path = r"C:\Users\User\Documents\Edge_Fall_Detection\data"

fall_folders = ["freeFall", "runFall", "walkFall"]
normal_folders = ["downSit", "runSit", "walkSit"]

data = []

def load_folder(folder_name, label):
    folder_path = os.path.join(base_path, folder_name)
    for file in os.listdir(folder_path):
        if file.endswith(".csv"):
            file_path = os.path.join(folder_path, file)
            df = pd.read_csv(file_path, sep=';')
            df["label"] = label
            data.append(df)

for folder in fall_folders:
    load_folder(folder, 1)

for folder in normal_folders:
    load_folder(folder, 0)

final_df = pd.concat(data, ignore_index=True)

if "Label" in final_df.columns:
    final_df = final_df.drop(columns=["Label"])

final_df = final_df[[
    "AccelerationX",
    "AccelerationY",
    "AccelerationZ",
    "label"
]]