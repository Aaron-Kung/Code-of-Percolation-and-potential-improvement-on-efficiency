#This program is to study the difference in efficiency between the two algorithms in various situations

#Algorithms a: by Boolean array to complete the percolation test (the same as handbook, items were appended to the list)

#Algorithms b: by Numeric array to complete the percolation test (different value of the item in array represents different status)

#Import modules for this project

from publish import *
import math
import numpy as np
import random
import matplotlib.pyplot as plt
from numpy import sqrt, linspace
from matplotlib.patches import Rectangle
import time


#Algorithms a (core before improving, from textbook)

def make_grid_a(n,p):
    A=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            x=random.random()
            if x<p:
                A[i,j]=True
            else:
                A[i,j]=False
    return A

def compute_fill_a(A):
    filllist=[]
    fillnonrepeat=[]
    a=int(sqrt(A.size))
    for k in range (a):
        if A[0,k]==True:
            filllist.append([0,k])                                        # item was appended to the list
    original=0
    final=A.size
    while original<final:
        for [i,j] in fillnonrepeat[original:]:
            if i>0:
                if A[i-1,j]==True:
                    filllist.append([i-1,j])                              # item was appended to the list
            if j>0:
                if A[i,j-1]==True:
                    filllist.append([i,j-1])                              # item was appended to the list
            if i<a-1:
                if A[i+1,j]==True:
                    filllist.append([i+1,j])                              # item was appended to the list
            if j<a-1:
                if A[i,j+1]==True:
                    filllist.append([i,j+1])                              # item was appended to the list
        original=len(fillnonrepeat)
        for item in filllist:
            if not item in fillnonrepeat:
                fillnonrepeat.append(item)
        final=len(fillnonrepeat)
    return(fillnonrepeat) 

def precolates_a(A):
    fillnonrepeat=compute_fill_a(A)
    a=int(sqrt(A.size))
    for i in range (a):
        if [a-1,i] in fillnonrepeat:
            return True
    return False

def C_a(a,n,p):
    success=0
    for i in range (n):
        if precolates_a(make_grid_a(a,p))==True:
            success=success+1
    fraction=success/n
    return(fraction)



#Algorithms b (idea is using an array with three states, for improvement in efficiency)

def make_grid_b(n,p):
    A=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            x=random.random()
            if x<p:
                A[i,j]=1
            else:
                A[i,j]=0
    return A
  
def compute_fill_b(A):
    a=int(sqrt(A.size))
    for k in range (a):
        if A[0,k]==1:
            A[0,k]=2                                                      # The value of the item in array was changed
    mark=1
    while mark==1:
        mark=0
        for i in range(a):
            for j in range(a):
                if A[i,j]==2:
                    if i>0:
                        if A[i-1,j]==1:
                            A[i-1,j]=2                                   # The value of the item in array was changed
                            mark=1
                    if j>0:
                        if A[i,j-1]==1:
                            A[i,j-1]=2                                   # The value of the item in array was changed
                            mark=1                    
                    if i<a-1:
                        if A[i+1,j]==1:
                            A[i+1,j]=2                                   # The value of the item in array was changed
                            mark=1
                    if j<a-1:
                        if A[i,j+1]==1:
                            A[i,j+1]=2                                   # The value of the item in array was changed
                            mark=1
    return(A)                                                            # The whole array was returned

def precolates_b(A):
    compute_fill_b(A)
    a=int(sqrt(A.size))
    for i in range (a):
        if A[a-1,i]==2:
            return True
    return False

def C_b(a,n,p):
    success=0
    for i in range (n):
        if precolates_b(make_grid_b(a,p))==True:
            success=success+1
    fraction=success/n
    return(fraction)

#code for testing efficiency for fixed sizes of grid (length 125,250,500)

for n in range (1):
    for a in range (3):
        start = time.time()   
        for x in range(70,71):
            C_b(125*2**a,10**n,0.01*x)
        end = time.time()                                  
        time2= end - start
        print(f"Time for Algorithms b for a={125*2**a},n={10**n} is {time2:.2f} s") 

        start = time.time()   
        for x in range(70,71):
            C_a(125*2**a,10**n,0.01*x)
        end = time.time()                                  
        time1= end - start                            
        print(f"Time for Algorithms a for a={125*2**a},n={10**n} is {time1:.2f} s") 

        print(f"Algorithms a is {time1-time2:.2f} s or {(time1/time2-1):.2f} times slower than Algorithms b")


#results
#Time for Algorithms b for a=125,n=1 is 0.23 s
#Time for Algorithms a for a=125,n=1 is 137.99 s
#Algorithms a is 137.75 s or 587.82 times slower than Algorithms b
#Time for Algorithms b for a=250,n=1 is 1.27 s
#Time for Algorithms a for a=250,n=1 is 3944.22 s
#Algorithms a is 3942.96 s or 3116.14 times slower than Algorithms b
#Time for Algorithms b for a=500,n=1 is 10.71 s
#Time for Algorithms a for a=500,n=1 is 178912.91 s
#Algorithms a is 178902.20 s or 16701.92 times slower than Algorithms b
