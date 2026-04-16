import matplotlib.pyplot as plt
import numpy as np

def plot_svm(df):
    plt.figure()
    plt.plot(df["Time"], df["SVM"])
    plt.title("Signal Vector Magnitude (SVM) Over Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("SVM")
    plt.savefig("../outputs/svm.png")

def plot_threshold(df, threshold=0.5):
    plt.figure()
    plt.plot(df["Time"], df["SVM"])
    plt.axhline(y=threshold)
    plt.title("Pre-Fall Detection (SVM Threshold)")
    plt.savefig("../outputs/threshold.png")

def plot_classification(df, threshold=0.5):
    labels = np.where(df["SVM"] < threshold, 1, 0)
    plt.figure()
    plt.plot(df["Time"], labels)
    plt.title("Pre-Impact Classification Output")
    plt.savefig("../outputs/classification.png")

def plot_realtime(final_df):
    plt.figure(figsize=(12,5))
    plt.plot(final_df['SVM'][500:2000])
    plt.axhline(y=2.5)
    plt.title("Real-time Fall Detection Event")
    plt.savefig("../outputs/realtime.png")