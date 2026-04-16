import numpy as np

def compute_svm(df):
    df["SVM"] = np.sqrt(
        df["AccelerationX"]**2 +
        df["AccelerationY"]**2 +
        df["AccelerationZ"]**2
    )
    return df