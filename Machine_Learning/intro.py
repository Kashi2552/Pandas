#        MACHINE LEARNING
# ============================


# Machine learning >>>  which enables the machine to learn the patterns from data 
# and make predictions or decisions without being programmed.

# Types of Machine Learning
# ==========================


# 1.Supervised Machine Learning:
# ===============================

# Type of machine learning in which a model learns from labeled data(features and target are given)
# where the input and expected output are provide during training.


#             1. Classification:
#                           Is a type of supervised learning used to predicta a category
#                           eg: Iris,disease classification    


# ALGORITHMS 
#===========

# 1. KNN  >>>  K nearest neighbour  >>>  classification,Regression
#=================================================================

# A supervised machine learning algorithm that predicts the output of a new point 
# looking at its nearest data points in the training dataset

# | Student | Hours Studied | Attendance | Result|
# |---------|---------------|------------|-------|
# |  A      |   1           |   50       |Fail   |
# |  B      |   2           |   55       |Fail   |
# |  C      |   3           |   60       |Fail   |
# |  D      |   5           |   75       |Pass   |
# |  E      |   6           |   80       |Pass   |
# |  F      |   7           |   90       |Pass   |

# new point    G (5,78)  (x1,y1)
# first point  A (1,50)  (x2,y2)


# Euclidean Distance Formula
# ==========================

# (x2 - x1)^2 + (y2 -y1)^2

# (1 -5)^2 + (50 - 78)^2  = 3.78

# 3.1,2.9,2.4,0.5,1.3,2.5
# 0.5,1.3,2.4,2.5,2.9,3.1

# k = 5

# 0.5,  3.2, 2.4,2.5, 2.9
# pass,pass,pass,fail,fail

# it chooses pass as the majority is pass
# pass count = 3
# fail count = 2

# k = 3
# It chooses 3 of them and choose the majority.


# 1.KNN             >> Distance Formula
# 2. Naive Bayes    >> Probability
# 3.Decision Tree   >> 
# 4.Random Forest   >> 
# 5.Xg boosting



#             2. Regression:
#                           Is a type of supervised learning used to predict the continuous numerical value.
#                           eg:houseprice,temperature,sales prediction

# Linear Regression
# Polynomial




# 2.Unsupervised Machine Learning
# ================================

# Type of learning where the machine learns the patterns from the data without the 
# expected output
# eg: Customer Segmentation

# 3.Reinforcement  

