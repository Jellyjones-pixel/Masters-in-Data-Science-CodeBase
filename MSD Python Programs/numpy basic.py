from marshal import version
import numpy
arr = numpy.array([1, 2, 3, 4, 5])
print(arr)
print(numpy.__version__)

#0-D Arrays
import numpy as np
arr = np.array(42)
print(arr)

#2-D arrays
import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)

#3-D arrays
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(arr)

#Summary
import numpy as np

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(b[0])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

#Additional array dimensions
import numpy as np

arr1 = np.array([10, 11, 12, 13, 14, 15])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.add(arr1, arr2)

print(newarr)

#Subtracting array
import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.subtract(arr1, arr2)

print(newarr)

#Quotient and Mod
import numpy as np

arr1 = np.array([10, 20, 30, 40, 50, 60])
arr2 = np.array([3, 7, 9, 8, 2, 33])

newarr = np.divmod(arr1, arr2)

print(newarr)
