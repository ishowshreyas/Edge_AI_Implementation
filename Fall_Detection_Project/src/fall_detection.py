import numpy as np

UPPER_THRESHOLD = 2.5 
LOWER_THRESHOLD = 0.5 
POST_FALL_WINDOW = 50 

def detect_fall_sequence(svm_data):
    fall_alerts = np.zeros_like(svm_data)
    
    for i in range(1, len(svm_data) - POST_FALL_WINDOW):
        if svm_data[i] < LOWER_THRESHOLD:
            impact_window = svm_data[i:i+10] 
            if np.any(impact_window > UPPER_THRESHOLD):
                post_activity = svm_data[i+10 : i+10+POST_FALL_WINDOW]
                variance = np.var(post_activity)
                if variance < 0.05:
                    fall_alerts[i+10] = 1 
                    
    return fall_alerts