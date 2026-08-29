#Q4. Write a function for matrix multiplication.
#It should support any dimensions and print errors where multiplication is impossible.

def mat_input(mat_name):
    rows, cols = map(int, input(f"Enter rows and columns for {mat_name}: ").split())
    mat = []
    print(f"Enter the elements of {mat_name} row-wise:")
    for i in range(rows):
        row = list(map(int, input().split()))
        mat.append(row)
    return mat

def mat_multiply(mat1, mat2):
    rows1, cols1 = len(mat1), len(mat1[0])
    rows2, cols2 = len(mat2), len(mat2[0])

    if cols1 != rows2:
        print("Matrix multiplication is not possible.")
        print(f"Number of columns in first matrix must be equal to number of rows in second matrix.")
        return None

    res_mat = [[0 for _ in range(cols2)] for _ in range(rows1)]
    for i in range(rows1):
        for j in range(cols2):
            for k in range(cols1):
                res_mat[i][j] += mat1[i][k] * mat2[k][j]
    return res_mat

if __name__ == "__main__":
    matA = mat_input("Matrix A")
    matB = mat_input("Matrix B")
    matC = mat_multiply(matA, matB)

    if matC is not None:
        print("Resultant Matrix after multiplication:")
        for row in matC:
            print(" ".join(map(str, row)))