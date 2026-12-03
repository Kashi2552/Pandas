"""
Random Forest:

is a versatile machine learning method capable of performing both regression and classification tasks. It is an ensemble learning technique that builds multiple decision trees during training and merges their predictions to improve accuracy and control overfitting.

"""
"""
Training Dataset

student study hours , attendsnce , previous marks ....

Tree 1              Tree 2              Tree 3

Pass                 Pass                 Fail

# Pass -2       Fail -1

Majority Voting

Final Prediction : Pass

ML supetrvised algorithm tobuild a model using training dataset and make predictions on test dataset.
It creates more than one tree(nearly 100) and combine the prediction of all tree
Then chooses the majority classes
It helps to reduce the overfitting in thr models 
Used in both classification and regression
features scaling in usually not required
categorial emcoding should be done

"""
"""
Student       Study_hours     Attendance       Result
=====================================================
A               1               60              Fail
B               2               50              Fail
C               3               60              Fail
D               4               70              Pass
E               5               80              Pass
F               6               90              Pass

# new_data >>> study_hours = 3.5 , attendance = 65%

Tree 1                  Tree 2                 Tree 3
study_hours < 3         Attendance < 60        study_hours < 4
|
3.5 < 3

To build a single decision tree , the algorithm randomly selcts rows from our 
original dataset onr by one

It continues until each bootstrap sample/bag reaches same size as training data

This process repeated from each decision tree in the random forest


Student       Study_hours      Result
======================================
A               1               Fail
B               2               Fail
C               3               Fail
D               4               Pass
E               5               Pass
F               6               Pass

=========================================================

Tree 1

A       1       Fail
C       3       Pass
C       3       Pass
E       5       Pass
F       6       Fail
A       1       Fail

Pass - 3 
Fail - 3

Gini = 1 - E pi**2
     
     = 1 - (3/6)**2 - (3/6)**2
      
     = 1 - 0.25 - 0.25

    = 0.5 -> PARENT GINI
==========================

Identify the best Gini

study_hours < 2.5

pass = 0, Fail = 2(left node True)

gini = 1 - (0/2)**2 - (2/2)**2

     = 1 - 0 - 1

     = 0 -> LEFT NODE GINI
    
pass = 3,Fail =1(right node False)

gini_right = 1 - (3/4)**2 - (1/4)**2

            = 1 - 0.5625 - 0.0625

            = 0.375 -> RIGHT NODE GINI

            
weighted gini = Number_observation in left node                         No_Observation_right
                --------------------------------  * gini_left_node  +  ---------------------- * gini_right
                Total observation in the sample                          Total_in sample

              = 2/6 * 0 + 4/6 * 0.375

              = 0.25                
"""