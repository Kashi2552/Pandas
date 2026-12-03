# DECISION TREE

"""
Supervised ML algorithm used for classification and regression.
It makes the prediction by applying series of decision rules,
In a tree like structure.

"""

# dataset >>> input,output

# using this dataset(features and target) we build a tree like structure
# using this data structure we make the predictions.

#=======================================================================

# node   >> root node , intermediate node

# node  -> features
# leafs -> target classes

#========================================================================

# Age     Ex     Pizza     Fit/Unfit

#  30     no      yes       unfit
#  40     yes     yes       fit
#  35     no      no        fit
#  32     yes     no        fit

# IMPURITY : 
#           Measures how mixed or uncertain the classes in a target column(mode).

# ENTROPY :
#           Measures of impurity in a dataset is called Entropy.

# Entropy = -E plog(P)   >>> P >>> Probability of class in target

"""
For Binary Class
================

Entropy = -(P(pass)* log_2 (P(pass)) - p(fail)* log_2(p(fail))

"""