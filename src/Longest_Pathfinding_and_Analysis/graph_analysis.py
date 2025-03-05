# -----------------------------------------English comments --------------------------------------------

import numpy as np

def analyze_directed_graph(matrix):
    t1 = [] # Input elements
    t2 = [] # Intermediate elements
    t3 = [] # Output elements
    t5 = [] # Internal connections
    t6 = [] # Single connections between output elements
    for pair in matrix:
        i, j = pair
        if i not in [x[1] for x in matrix] and i not in t1:
            t1.append(i)
        elif i in [x[1] for x in matrix] and j!=0 and i not in t2:
            t2.append(i)
        elif j == 0 and i not in t3:
            t3.append(i)
    for pair in matrix:
        i, j = pair
        if i in t2 and j in t2:
            t5.append(pair)
        if i in t3 and j!=0 and j not in [x[0] for x in t6]:
            t6.append(pair)
    t1_count = len(t1) # Number of input elements
    t2_count = len(t2) # Number of intermediate elements
    t3_count = len(t3) # Number of output elements
    t5_count = len(t5) # Number of internal connections
    t6_count = len(t6) # Number of single connections between output elements
    m = max(max(pair) for pair in matrix) # Number of graph vertices
    km = t2_count / m # Coefficient of intermediate elements
    print("Number of input elements (t1_count):", t1_count)
    print("Input elements (t1):", t1)
    print("Number of intermediate elements (t2_count):", t2_count)
    print("Intermediate elements (t2):", t2)
    print("Number of output elements (t3_count):", t3_count)
    print("Output elements (t3):", t3)
    print("Number of internal connections (t5_count):", t5_count)
    print("Internal connections (t5):", t5)
    print("Number of single connections between output elements (t6_count):", t6_count)
    print("Single connections between output elements (t6):", t6)
    print("Coefficient of intermediate elements (km):", km)
    return t1, t2, t3, t5, t6, km

def create_adjacency_matrix(matrix):
    max_element = max(max(pair) for pair in matrix)  # Find the maximum element in the matrix to construct the adjacency matrix
    size = max_element  # Size of the adjacency matrix
    A = [[0] * size for _ in range(size)]  # Adjacency matrix initialized with zeros

    for pair in matrix:
        i, j = pair
        if j != 0:  # Ignore elements where j is 0
            A[i - 1][j - 1] = 1  # Set corresponding elements to 1

    return A

def count_formally_disconnected_elements(matrix):
    disconnected_columns = [all(row[i] == 0 for row in matrix) for i in range(len(matrix[0]))]
    t4_count = sum(disconnected_columns)
    t4_list = [i + 1 for i, disconnected in enumerate(disconnected_columns) if disconnected]
    return t4_count, t4_list

# Example:
matrix = [[1, 15], [1, 13], [1, 17], [1, 19], [1, 25],[1, 9], [2, 3], [3, 12], [4, 5], [5, 9], [6, 14], [7, 0], [8, 7], [9, 0],
          [10, 7], [11, 0], [12, 11], [13, 9], [14, 0], [15, 17], [16, 13], [17, 14], [18, 7], [19, 18], [20, 21],
          [21, 8], [22, 20], [22, 10], [22, 18], [22, 6], [23, 25], [23, 13], [23, 19], [24, 2], [24, 16], [24, 10],
          [24, 4], [24, 6], [24, 20], [25, 3]]

t1, t2, t3, t5, t6, km = analyze_directed_graph(matrix)
adjacency_matrix = create_adjacency_matrix(matrix)
delta = np.zeros_like(adjacency_matrix)
current_power = 1
kmo_sum = 0

while True:
    A_power = np.linalg.matrix_power(adjacency_matrix, current_power)
    delta += A_power

    # Check for cycle
    if np.any(np.diag(A_power) != 0):
        print(f"The graph has a cycle of length {current_power}. Further operations are stopped.")
        break

    t4_count, t4_list = count_formally_disconnected_elements(A_power)
    t7_count = t4_count - current_power
    kmo = t7_count /t4_count
    kmo_sum += kmo
    print('\n')
    print(f"A adjacency matrix^{current_power}:")
    for row in A_power:
        print(row)
    print("Number of formally disconnected elements (t4_count):", t4_count)
    print("Formally disconnected elements (t4_list):", t4_list)
    print("Number of sequentially formed elements by cycles (t7_count):", t7_count)
    print("Coefficient of intermediate elements usage (kmo):", kmo)

    if np.all(A_power == 0):
        break
    current_power += 1
N = current_power  # Store N without subtracting 1 for later use
system_order = N - 1  # System order (or the longest path length)
k = 2* len(t6) / (len(t3)*(len(t3)-1))
kmo_avg = kmo_sum /N

print("System order (or longest path length):", system_order)
print('\n')
print("Reachability matrix (delta):")

for row in delta:
    print(row)

print('Repetition coefficient (k):', k)
print("Coefficient of intermediate elements (km):", km)
print("Averaged kmo:", kmo_avg)

if abs(km-kmo_avg) <= 0.01:
    print('The document circulation process in the system is organized rationally.')
else:
    print('The document circulation process in the system is not organized rationally.')
print('Graph analysis successfully completed. End.')

# -----------------------------------------Armenian comments --------------------------------------------
#
# import numpy as np
#
#
# def analyze_directed_graph(matrix):
#     t1 = [] # Մուտքային տարրեր
#     t2 = [] # Միջանկյալ տարրեր
#     t3 = [] # Ելքային տարրեր
#     t5 = [] # Ներքին կապերը
#     t6 = [] # Ելքային տարրերի միջև միավոր կապերը
#     for pair in matrix:
#         i, j = pair
#         if i not in [x[1] for x in matrix] and i not in t1:
#             t1.append(i)
#         elif i in [x[1] for x in matrix] and j!=0 and i not in t2:
#             t2.append(i)
#         elif j == 0 and i not in t3:
#             t3.append(i)
#     for pair in matrix:
#         i, j = pair
#         if i in t2 and j in t2:
#             t5.append(pair)
#         if i in t3 and j!=0 and j not in [x[0] for x in t6]:
#             t6.append(pair)
#     t1_count = len(t1) # Մուտքային տարրերի քանակը
#     t2_count = len(t2) # Միջանկյալ տարրերի քանակը
#     t3_count = len(t3) # Ելքային տարրերի քանակը
#     t5_count = len(t5) # Ներքին կապերի թիվը
#     t6_count = len(t6) # Ելքային տարրերի միջև միավոր կապերի թիվը
#     m = max(max(pair) for pair in matrix) # Գրաֆի գագաթների քանակը
#     km = t2_count / m # Միջանկյալ տարրերի գործակիցը
#     print("Մուտքային տարրերի քանակը (t1_count):", t1_count)
#     print("Մուտքային տարրեր (t1):", t1)
#     print("Միջանկյալ տարրերի քանակը (t2_count):", t2_count)
#     print("Միջանկյալ տարրեր (t2):", t2)
#     print("Ելքային տարրերի քանակը (t3_count):", t3_count)
#     print("Ելքային տարրեր (t3):", t3)
#     print("Ներքին կապերի թիվը (t5_count):", t5_count)
#     print("Ներքին կապերը (t5):", t5)
#     print("Ելքային տարրերի միջև միավոր կապերի թիվը (t6_count):", t6_count)
#     print("Ելքային տարրերի միջև միավոր կապերը (t6):", t6)
#     print("Միջանկյալ տարրերի գործակիցը (km):", km)
#     return t1, t2, t3, t5, t6, km
#
#
# def create_adjacency_matrix(matrix):
#     max_element = max(max(pair) for pair in matrix)  # Գտնում ենք մատրիցայի առավելագույն տարրը, որ ըստ դրա կազմենք արդեն մատրիցը
#     size = max_element  # Հարևանության մատրիցի չափը
#     A = [[0] * size for _ in range(size)]  # Զրո տարրերով հարևանության մատրից, որ հետո լցնենք
#
#     for pair in matrix:
#         i, j = pair
#         if j != 0:  # անտեսել այն տարրերը, որտեղ j-ն 0 է
#             A[i - 1][j - 1] = 1  # համապատասխան տարրերը 1 նշանակել
#
#     return A
#
#
# def count_formally_disconnected_elements(matrix):
#     disconnected_columns = [all(row[i] == 0 for row in matrix) for i in range(len(matrix[0]))]
#     t4_count = sum(disconnected_columns)
#     t4_list = [i + 1 for i, disconnected in enumerate(disconnected_columns) if disconnected]
#     return t4_count, t4_list
#
# # Իմ օրինակը:
# matrix = [[1, 15], [1, 13], [1, 17], [1, 19], [1, 25],[1, 9], [2, 3], [3, 12], [4, 5], [5, 9], [6, 14], [7, 0], [8, 7], [9, 0],
#           [10, 7], [11, 0], [12, 11], [13, 9], [14, 0], [15, 17], [16, 13], [17, 14], [18, 7], [19, 18], [20, 21],
#           [21, 8], [22, 20], [22, 10], [22, 18], [22, 6], [23, 25], [23, 13], [23, 19], [24, 2], [24, 16], [24, 10],
#           [24, 4], [24, 6], [24, 20], [25, 3]]
#
# t1, t2, t3, t5, t6, km = analyze_directed_graph(matrix)
# adjacency_matrix = create_adjacency_matrix(matrix)
# delta = np.zeros_like(adjacency_matrix)
# current_power = 1
# kmo_sum = 0
#
#
# while True:
#     A_power = np.linalg.matrix_power(adjacency_matrix, current_power)
#     delta += A_power
#
#     # Կոնտուրի ստուգումը
#     if np.any(np.diag(A_power) != 0):
#         print(f"Գրաֆն ունի {current_power} երկարությամբ կոնտուր։ Հետագա գործողությունները դադարեցված են։")
#         break
#
#     t4_count, t4_list = count_formally_disconnected_elements(A_power)
#     t7_count = t4_count - current_power
#     kmo = t7_count /t4_count
#     kmo_sum += kmo
#     print('\n')
#     print(f"A հարևանության մատրից^{current_power}:")
#     for row in A_power:
#         print(row)
#     print("Ֆորմալ անջատված տարրերի քանակը (t4_count):", t4_count)
#     print("Ֆորմալ անջատված տարրերը (t4_list):", t4_list)
#     print("Հաջորդաբար, ըստ տակտերի ձևավորվող տարրերի թիվը (t7_count):", t7_count)
#     print("Միջանկյալ տարրերի օգտագործման գործակիցը (kmo):", kmo)
#
#     if np.all(A_power == 0):
#         break
#     current_power += 1
# N = current_power  # Պահում ենք N -ը առանց 1 հանելու, հետագայում պետք կգա
# system_order = N - 1  # Համակարգի կարգը
# k = 2* len(t6) / len(t3)*(len(t3)-1)
# kmo_avg = kmo_sum /N
#
# print("Համակարգի կարգ (կամ ամենաերար ճանապարհի երկարությունը):", system_order)
# print('\n')
# print("Հասանելիության մատրից (դելտա):")
#
# for row in delta:
#     print(row)
#
# print('k կրկնման գործակից։', k)
# print("Միջանկյալ տարրերի գործակիցը (km):", km)
# print("kmo միջինացված:", kmo_avg)
#
# if abs(km-kmo_avg)<=0.01:
#     print('Համակարգում փաստաթղթաշրջանառության գործընթացը կազմակերպված է ռացիոնալ ձևով։')
# else:
#     print('Համակարգում փաստաթղթաշրջանառության գործընթացը կազմակերպված է ոչ ռացիոնալ ձևով։')
# print('Գրաֆի վերլուծությունը հաջողությամբ կատարված է։ Ավարտ։')
