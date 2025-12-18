# Author: Orhun Guder
# Date: 15.12.2025
# <3

# The following program takes an INPUT file in txt form (example given in repo)
# that contains the evaluations of f at 2^v points
# which are input in a single line, and the input order 
# is expected to be in binary number order.For example:
# {value of f(0,0,0)},{value of f(0,0,1)},{value of f(0,1,0)}...
# and the second input line, the input vector r
# and it also takes as parameter the prime p
# and OUTPUTS the value of the multilinear extension of f at point r.

# how to run: python3 program.py {path_to_input_file} {p} {optional "-o" flag}
# add -o flag for result only, with the optimal fast function and no other helpful prints.

import sys

# helper function
def convert_to_binary_array(number, v):
	"""
	Converts a number to a binary list of size v.
	"""
	return [(number >> i) & 1 for i in range(v - 1, -1, -1)]

optimal = '-o' in sys.argv
# print(f"optimal is: {optimal}")
input_file_path = sys.argv[1]
p = int(sys.argv[2])
input_file = open(input_file_path)
# print(input_file.read())
# get evaluations
evaluations_string = input_file.readline()
evaluations = evaluations_string.split(", ")
n = len(evaluations)
evaluations[n - 1] = evaluations[n - 1][:-1]
for i in range(n):
	evaluations[i] = int(evaluations[i])
if not optimal:
	print(f"Evaluations of f are: {evaluations}\n")
	print(f"The prime p is: {p}\n")

# get r
r_string = (input_file.readline())
r = r_string.split(", ")
v = len(r)
r[v - 1] = r[v - 1][:-1]
for i in range(v):
	r[i] = int(r[i])
if not optimal:
	print(f"The input vector r is: {r}\n")

# done getting input
# we have two ways of calculating: either the formulaic method
# or the more optimal tree evaluation method. both are implemented
# for showcasing, although the unoptimal one is called for showcasing
# reasons. If you would like only the optimal version, use the 
# -o flag when running this file.


if(optimal == False):
		# now we have to calculate the multilinear lagrange interpolation of f
		# let us start by calculating first the chi values at vector r
		chi_values = []
		for j in range(n): # calculate every chi_w 1 through n. Below loop calculates chi_j
			multiplication_result = 1
			w = convert_to_binary_array(j,v)
			#print(f"j is:{j}, v is {v}, binary array is {w}")
			for i in range(v): # multiply every result 1 through v. this loop calculates the mult result for chi_j
				multiplication_result *= ( (r[i] * w[i]) + (1 - r[i]) * (1 - w[i]) )
			chi_values.append(multiplication_result % p) # modulo field p
		print(f"chi values are: {chi_values}\n")
		# now we just calculate the multilinear extensions value at r
		result = 0
		for i in range(n):
			result += (chi_values[i] * evaluations[i]) % p
		result = result % p
		print(f"final result is: {result}")

# this function is for calculating f_lde(r) using fewer calculations
# as detailed in page 31-32, lemma 3.8
def optimalCalculate(r, p, f_values):
	# initialized with a 1 so that multiplying first r1 and (1 - r1) 
	# behaves as expected
	calculation_tree = [1]
	for i in range(len(r)): # for every r_i
		# for every array element, multiply it by r_i and (1 - r_i) and 
		# delete the multiplied entry, and add these two new ones instead
		new_calculation_tree = []
		for j in range(len(calculation_tree)):
			curr = calculation_tree.pop(0)
			first_append = (1 - r[i]) * curr
			second_append = r[i] * curr
			new_calculation_tree.append(first_append % p)
			new_calculation_tree.append(second_append % p)
		calculation_tree = new_calculation_tree
	# we are done with the calculation tree. Now we need to calculate final val
	returnSum = 0
	for i in range(len(calculation_tree)):
		calculation_tree[i] = calculation_tree[i] * f_values[i]
		returnSum += calculation_tree[i]
	return returnSum%p
if optimal:
	print(f"result with fast calculation: {optimalCalculate(r, p, evaluations)}")
input_file.close()
