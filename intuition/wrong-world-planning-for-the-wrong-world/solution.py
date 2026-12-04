import math
from math import log2
def wasted(true_chances, planned_chances):
    # true_chances: how often each outcome really happens
    # planned_chances: the chances you set your questions up for
    # return the extra yes/no questions per outcome, on average
    extra = 0
    for p, q in zip(true_chances, planned_chances):
        plan_ques = log2(1/q)
        true_ques = log2(1/p)
        extra += (plan_ques - true_ques) * p
    return extra
    pass
