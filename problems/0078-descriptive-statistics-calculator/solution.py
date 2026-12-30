import numpy as np
def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    mean = np.mean(data)
    median = np.median(data)
    values, count = np.unique(data, return_counts = True)
    mode = values[np.argmax(count)]
    standard_deviation=np.std(data)
    variance = np.var(data)
    q_25, q_50, q_75 = np.percentile(data, [25, 50, 75])
    iqr = q_75 - q_25
    return {
    "mean": mean,
    "median": median,
    "mode": mode,
    "variance": variance,
    "standard_deviation": standard_deviation,
    "25th_percentile": q_25,
    "50th_percentile": q_50,
    "75th_percentile": q_75,
    "interquartile_range": iqr
}



    