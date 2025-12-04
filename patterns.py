#hollow square
n = 5   
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


#hollow rectangle
rows=4
cols=5
for i in range(rows):
    for j in range(cols):
        if i==0 or i==rows-1 or j==0 or j==cols-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


#hollow right angled triangle right aligned
n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==i or j==1  or i==n:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print( )


#hollow right angled triangle right aligned
n = 5
for r in range(1, n+1):
    print(' ' * (n - r), end='')            # leading spaces to right-align
    if r == 1 or r == n:
        print('*' * r)                      # first and last row filled
    else:
        print('*' + ' ' * (r - 2) + '*')    # hollow middle rows

#Hollow inverted right angled triangle(left aligned)
n = 5
for i in range(n, 0, -1):
    for j in range(1, i+1):
        if i == n or j == 1 or j == i:   # borders
            print("*", end="")
        else:
            print(" ", end="")
    print()

#hollow inverted triangle right aligned
n = 5
for i in range(n, 0, -1):
    print(" " * (n - i), end="")
    for j in range(1, i+1):
        if i == n or j == 1 or j == i:   # borders
            print("*", end="")
        else:
            print(" ", end="")
    print()


#hollow pyramid pattern
n = 5
for i in range(1, n+1):
    print(" " * (n - i), end="")
    for j in range(1, 2*i):
        if j == 1 or j == 2*i-1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

#Hollow Diamond Pattern
n = 5
# Upper part
for i in range(1, n+1):
    print(" " * (n - i), end="")
    for j in range(1, 2*i):
        if j == 1 or j == 2*i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
# Lower part
for i in range(n-1, 0, -1):
    print(" " * (n - i), end="")
    for j in range(1, 2*i):
        if j == 1 or j == 2*i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()


#Hollow Butterfly Pattern
n = 5

# Upper wings
for i in range(1, n+1):
    for j in range(1, i+1):
        if j == 1 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    print(" " * (2*(n-i)), end="")
    for j in range(1, i+1):
        if j == 1 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Lower wings
for i in range(n, 0, -1):
    for j in range(1, i+1):
        if j == 1 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    print(" " * (2*(n-i)), end="")
    for j in range(1, i+1):
        if j == 1 or j == i:
            print("*", end="")
        else:
            print(" ", end="")
    print()



#Hollow Hourglass Pattern
n = 5

# Upper inverted part
for i in range(n, 0, -1):
    print(" " * (n - i), end="")
    for j in range(1, 2*i):
        if j == 1 or j == 2*i - 1:   # left & right border
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Lower normal part
for i in range(2, n+1):
    print(" " * (n - i), end="")
    for j in range(1, 2*i):
        if j == 1 or j == 2*i - 1:   # left & right border
            print("*", end="")
        else:
            print(" ", end="")
    print()

