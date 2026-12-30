import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""

    # Convert values into a NumPy array
    values = np.array(values)

    # Create empty dictionaries
    CV = {}
    grouped = {}

    # Group measurements by their corresponding labels
    for name, value in zip(groups, values):
        grouped.setdefault(name, []).append(value)

    # Loop through each group and its values
    for name, val in grouped.items():
        # Calculate the number of observations and mean
        n = len(val)
        mean = np.mean(val)
        # Check special conditions
        if n < 2 or mean == 0:
            CV[name] = None
            continue
        # Calculate sample standard deviation
        std = np.std(val, ddof=1)
        # Calculate and store the corrected CV for each group
        CV[name] = (1 + (1 / (4 * n))) * (std / abs(mean))

    # Return the complete dictionary
    return CV