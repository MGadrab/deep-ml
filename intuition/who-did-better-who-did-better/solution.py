import numpy as np
def standout(score, class_scores):
    unusual = score - sum(class_scores) / len(class_scores)
    unusual = unusual/np.std(class_scores)
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusua it is: 0 = average, positive = above
    return unusual 
