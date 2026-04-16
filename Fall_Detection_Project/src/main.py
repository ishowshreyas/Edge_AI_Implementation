from data_loader import final_df
from feature_engineering import compute_svm
from fall_detection import detect_fall_sequence
from plot_graphs import *

# Compute SVM
final_df = compute_svm(final_df)

# Detect falls
svm_values = final_df["SVM"].values
final_df['is_fall_detected'] = detect_fall_sequence(svm_values)

# Generate graphs
plot_svm(final_df)
plot_threshold(final_df)
plot_classification(final_df)
plot_realtime(final_df)

print("Pipeline executed successfully")