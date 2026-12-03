# 1000 Observations

# 900 ======> negative
# 100 ======> positive

# Sampling , Smoothing 
# are methods to balance the imbalanced dataset

# 90% accuracy 
# Recall
# Precision

# negative ======> correct
# positive ======> incorrect


# ReCall >>>  Positive 
# ReCall >>> Negative 
# Precision >>> 80 positive 

# RECALL
# ======
# Out of all actual positive cases how many did the model
# actually predict correctly(TP)

# recall = TP / TP + FN
# recall = TN / TN + FP

# PRECISION
# =========
# Out of all cases the model predicted as positive 
# how many of them are actually positive 

# precision = TP / TP + FP
# precision = TN / TN + FN



# CONFUSION MATRIX 

# 40    25 

# 15    30 

# TN = 40 
# FP = 25
# TP = 30
# FN = 15


# Recall = TP / TP + FN
#        = 30 / 30 + 15
#        = 2 /3
#        = 0.6

# Recall = TN / TN + FP
#        = 40 / 40 + 25
#        = 8 / 13
#        = 0.61

# Precision = TP / TP + FP
#           = 30 / 30 + 25
#           = 6 / 11
#           = 0.54

# Precision = TN / TN + FN
#           = 40 / 40 + 15
#           = 8 / 11
#           = 0.72

# f1-score 1  =  2 * (recall 1 * precision 1)
#                   -------------------------
#                     recall 1 + precision 1

# f1-score 0  =  2 * (recall 0 * precision 0)
#                   -------------------------
#                     recall 0 + precision 0

# f1-score 1  = 2 * 0.61 * 0.72
#                   -----------
#                   0.61 + 0.72
#             = 0.57


# f1-score 0  = 2 * 0.6 * 0.54
#                   -----------
#                   0.6 + 0.54
#             = 0.66


# MacroF1   = f1(0) + f1(0)
#             -------------     = 0.62
#                   2


# weighted_average = (f1_0 * support_0) + (f1_1 * support_1)
#                    ---------------------------------------
#                                       2

# weighted_avg_recall = recall(1) + recall (0)
#                       ----------------------
#                                   2

#                     =   0.61 + 0.6
#                         ----------        =  0.35
#                             2

# weighted_avg_precision = precision(1) + precision(0)
#                          ---------------------------
#                                       2

#                        =   0.54 + 0.72 
#                            -----------     = 0.63
#                                2


# macro_avg_recall  = recall(1) * support (1) + recall (0) * support (0)
#                     --------------------------------------------------
#                               total number of datapoints

