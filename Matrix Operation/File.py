import numpy as np

while True:
    print("\nMatrix Operations Tool")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "6":
        print("Exit")
        break

    r1 = int(input("Enter rows of matrix 1: "))
    c1 = int(input("Enter columns of matrix 1: "))
    print("Enter elements of matrix 1:")
    m1 = []
    for i in range(r1):
        m1.append(list(map(int, input().split())))
    A = np.array(m1)

    if choice != "4" and choice != "5":
        r2 = int(input("Enter rows of matrix 2: "))
        c2 = int(input("Enter columns of matrix 2: "))
        print("Enter elements of matrix 2:")
        m2 = []
        for i in range(r2):
            m2.append(list(map(int, input().split())))
        B = np.array(m2)

    if choice == "1":
        if A.shape == B.shape:
            print("Result:\n", A + B)
        else:
            print("Addition not possible")

    elif choice == "2":
        if A.shape == B.shape:
            print("Result:\n", A - B)
        else:
            print("Subtraction not possible")

    elif choice == "3":
        if A.shape[1] == B.shape[0]:
            print("Result:\n", np.dot(A, B))
        else:
            print("Multiplication not possible")

    elif choice == "4":
        print("Transpose:\n", A.T)

    elif choice == "5":
        if r1 == c1:
            print("Determinant:", np.linalg.det(A))
        else:
            print("Determinant not possible (Matrix not square)")

    else:
        print("Invalid choice")

            
                
              
               
