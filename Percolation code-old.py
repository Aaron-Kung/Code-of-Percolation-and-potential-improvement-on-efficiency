from publish import *
import math
import numpy as np
import random
import matplotlib.pyplot as plt
from numpy import sqrt, linspace
from matplotlib.patches import Rectangle

#C.1

def make_grid(n,p):
    A=np.zeros((n,n))                                   #Create a n*n matrix.
    for i in range(n):                                  #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range(n):
            x=random.random()                           #Generates a number uniform and randomly from [0,1], for every p in [0,1], the probability x less than p is p by uniform distribution of x.
            if x<p:
                A[i,j]=True                             #Probability of p being True(i.e. open)
            else:
                A[i,j]=False                            #Otherwise, the grid is closed
    return A

print()
print("The result of Question C.1 is:")
print()
print("The samples run by the function make_grid(n,p) are:")
print()
for k in range(5):                                      #Draw 5 samples to verify the empirical probability for open site is p or not
    p=random.random()
    n=0
    while n==0:                                         #The size shall not be 0
        n=int(100*random.random())                      #The size is the square of a random integer below 100
    A=make_grid(n,p)                                    #a grid is made, with both n and p are random 
    t=0                                                 #Counter for the number of open sites
    for i in range (n):                                 #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range(n):
            if A[i,j]==True:
                t=t+1                                   #Everytime an open site is found, t increased by 1
    print ( f"The probability supposed to be True is {p:.2f}, while the probability of actually being true is {t/n**2:.2f}, the difference is {p-t/n**2:.2f}.")    #Empirical probability is open sites over size of matrix
print()
print("This is the end of the result of Question C1.")

#C.2

def visualise_grid(A): 
    fig, ax = plt.subplots()
    a=int(sqrt(A.size))                                 #The square of length gives the number of sites, hence, a is the square root of size.
    ax.set_xlim(0,a)                                    #x and y coordinates takes value from 0 to a-1
    ax.set_ylim(0,a)
    ax.set_aspect('equal', 'box')
    ax.xaxis.set_major_locator(plt.NullLocator())
    ax.yaxis.set_major_locator(plt.NullLocator())
    for i in range(a):                                  #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range(a):
            if A[i,j] ==True:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='white')         
                #The first coordinate in matrix is the row number, counting vertically. But the Cartesian x-coordinate (which is the first coordinate)is counting horizontally. Hence, transpose the coordinate.
                #In matrix, the sites at top have smaller row number while in Cartesian, y-coordinates increases up the row. Hence, ith row in matrix corresponds to a-1-i y-coordinate
                #True means open, coloured in white
            else:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='black')    #Otherwise closed, colour in black      
            ax.add_patch(rect1)          
    plt.show( )

print()
print("The result of Question C.2 is:")
print()
print("The 10X10 sample grids with random probability of being True visualised by the function visualise_grid are:")
print()
for k in range(5):
    p=random.random()
    visualise_grid(make_grid(10,p))                     #visualise 5 10*10 grids with random p as example
print()
print("This is the end of the result of Question C2.")


#C.3

def visualise_fill(A,fill): 
    fig, ax = plt.subplots()                            
    a=int(sqrt(A.size))                                 #The square of length gives the number of sites, hence, a is the square root of size.
    ax.set_xlim(0,a)
    ax.set_ylim(0,a)
    ax.set_aspect('equal', 'box')
    ax.xaxis.set_major_locator(plt.NullLocator())
    ax.yaxis.set_major_locator(plt.NullLocator())
    for i in range(a):                                  #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range(a):
            if A[i,j]==True:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='white')        
                #The first coordinate in matrix is the row number, counting vertically. But the Cartesian x-coordinate (which is the first coordinate)is counting horizontally. Hence, transpose the coordinate.
                #In matrix, the sites at top have smaller row number while in Cartesian, y-coordinates increases up the row. Hence, ith row in matrix corresponds to a-1-i y-coordinate.
                #First colour open sites in white.
                if fill[i,j] ==True:
                    rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='blue')     #But if it is also filled, then cover the white with blue.     
            else:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='black')        #Otherwise must be closed, and colour in black.   
            ax.add_patch(rect1)          
    plt.show( )


print()
print("The result of Question C.3 is:")                 
print()
print("The 3X3 sample grids with hand-crafted data visualised by the function visualise_fill are:")         #Plot 2 hand-crafted example, the first of which have fill status all False as required
print()
visualise_fill(np.array([[False,False,False],[True,True,False],[False,True,True]]),np.array([[False,False,False],[False,False,False],[False,False,False]]))
visualise_fill(np.array([[False,True,False],[True,True,False],[False,False,True]]),np.array([[False,True,False],[True,True,False],[False,False,False]]))
print()
print("This is the end of the result of Question C3.")

#C.4

def compute_fill(A):
    filllist=[]
    fillnonrepeat=[]                                    #Create 2 seprate lists, the filllist operates the precolation and fillnonrepeat selects the elements that is not previously included.
    a=int(sqrt(A.size))                                 #The square of length gives the number of sites, hence, a is the square root of size.
    for k in range (a):                                 #On the first row of matrix, if it is open, then it is filled.
        if A[0,k]==True:
            filllist.append([0,k])                      
    original=0                                          #Original counts the the number of filled sites before the operation, automatically set 0 initially.
    final=A.size                                        #Final counts the number after the operation, automatically set to be the size of the grid
    while original<final:                               #The loop is breaked if original==final(i.e. The operation does not give new filled sites, precolation completed)
        for [i,j] in fillnonrepeat[original:]:          #Iterates for the newly filled sites (previous sites have already undergone the operation)
            if i>0:
                if A[i-1,j]==True:                      #If a site in the matrix is filled(blue), not leftmost, and the site on the left is open(white), then the site on the left is also filled(blue). 
                    filllist.append([i-1,j])            #Add the new filled site in to filllist for next step.
            if j>0:
                if A[i,j-1]==True:                      #If a site in the matrix is filled(blue), not upmost, and the site on the up side is open(white), then the site on the up side is also filled(blue). 
                    filllist.append([i,j-1])            #Add the new filled site in to filllist for next step.
            if i<a-1:
                if A[i+1,j]==True:                      #If a site in the matrix is filled(blue), not rightmost, and the site on the right is open(white), then the site on the right is also filled(blue). 
                    filllist.append([i+1,j])            #Add the new filled site in to filllist for next step.
            if j<a-1:
                if A[i,j+1]==True:                      #If a site in the matrix is filled(blue), not downmost, and the site on the down side is open(white), then the site on the down side is also filled(blue).  
                    filllist.append([i,j+1])            #Add the new filled site in to filllist for next step. 
        original=len(fillnonrepeat)                     #Original counts the filled grids before the operation in filling fillnonrepeat.
        for item in filllist:
            if not item in fillnonrepeat:
                fillnonrepeat.append(item)              #For the sites being precolated, if it is not previously in fillnonrepeat, then add it in. This methods avoids repetition.
        final=len(fillnonrepeat)                        #Final counts the filled grids after the operation in filling fillnonrepeat.
    return(fillnonrepeat)

print()
print("The result of Question C.4 will be shown together with Question C.5.")
print()


#C.5

def precolates(A):
    fillnonrepeat=compute_fill(A)                       #Find the filled by the previous function
    a=int(sqrt(A.size))                                 #The square of length gives the number of sites, hence, a is the square root of size.
    for i in range (a):
        if [a-1,i] in fillnonrepeat:                    #If any sites at the bottom is filled, then precolates, the function gives True.
            return True
    return False                                        #Otherwise, does not precolate, gives False.

print()
print("The result of Question C.4 and C.5 is:")
print()
print("The fill status titling with whether percolates or not of 10 samples of a 20X20 grid with p=0.6 are visualised as follows:")
print()
for k in range (10):                                    #draw 10 sample grids as required.
    n=20                                                #Length=20
    A=make_grid(n,0.6)                                  #Using probability of 0.6 as required
    fill=np.zeros((n,n))                                #Create array(in matrix form)
    for i in range (n):                                 #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range (n):
            fill[i,j]=[i,j] in compute_fill(A)          #The fill status is checked by whether in the fillnonrepeat list
    fig, ax = plt.subplots()
    a=int(sqrt(A.size))                                 #The square of length gives the number of sites, hence, a is the square root of size.
    ax.set_xlim(0,a)
    ax.set_ylim(0,a)
    ax.set_aspect('equal', 'box')
    ax.xaxis.set_major_locator(plt.NullLocator())
    ax.yaxis.set_major_locator(plt.NullLocator())
    for i in range(a):                                  #For a n*n matrix, datas in each row and each column shall be processed.
        for j in range(a):
            if A[i,j]==True:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='white')
                #The first coordinate in matrix is the row number, counting vertically. But the Cartesian x-coordinate (which is the first coordinate)is counting horizontally. Hence, transpose the coordinate.
                #In matrix, the sites at top have smaller row number while in Cartesian, y-coordinates increases up the row. Hence, ith row in matrix corresponds to a-1-i y-coordinate
                #First colour open sites in white
                if fill[i,j] ==True:
                    rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='blue')     #But if it is also filled, then cover the white with blue. 
            else:
                rect1 = Rectangle((j,a-1-i), 1, 1, linewidth=1,edgecolor='black', facecolor='black')        #Otherwise must be closed, and colour in black.
            ax.add_patch(rect1)          
    fig.suptitle(precolates(A))                         #The title indicates whether precolates or not.
    plt.show( )
print()
print("This is the end of the result of Question C4 and C5.")

#C.6

def C(p):
    N=200                                               #Draw 50 samples to compute C(p)
    success=0                                           #Counter for the number of graph precolates
    for i in range (N):
        if precolates(make_grid(20,p))==True:
            success=success+1                           #Everytime precolates, counter increases by 1
    fraction=success/N                                  #This fraction gives an stimate for C(p) by the empirical probability.
    return(fraction)


print()
print("The result of Question C.6 is:")
print()
print("The percolation probability as a function of the vacancy pribability is:")
print()
ps=[0.001*x for x in range(400,701)]                    #ps are ranges from 40% to 70%, increases by 0.1% every time
Cs=[C(p) for p in ps]                                   #For each such p, calculate the empirical C(p)
plt.grid()
plt.plot(ps,Cs,'--or',linewidth=0.5,markersize=0.5)
plt.xlabel('p')
plt.ylabel('C(p)')
plt.title('plot for C(p) against p')
plt.show()
print()
print("This is the end of the result of Question C6.")


publish()
