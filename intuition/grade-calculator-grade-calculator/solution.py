def final_grade(scores, weights):
    print("Input:", scores, weights)

    final = 0
    total_weight = sum(weights)
    for i, score in enumerate(scores):
        grade = score * (weights[i] / total_weight)
        final += grade

    print("Loop finished")
    return final