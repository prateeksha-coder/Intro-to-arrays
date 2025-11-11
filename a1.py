# mean of an array = sum of elements / number of elements
def arraymean(arr, arr_size):

  total_sum = 0
  for i in range(0, arr_size):
    total_sum += arr[i]

  return float(total_sum/arr_size)

# median for a sorted array depends if size is even or odd
def arraymedian(arr, arr_size):

  # sort array
  sorted(arr)

  # return element for even and odd size array
  if arr_size % 2 != 0:
    return float(arr[int(arr_size/2)])

  return float((arr[int((arr_size-1)/2)] +
        arr[int(arr_size/2)])/2.0)

arr = [1,4,5,2,5,8,5,2,6,8]
arr_size = len(arr)

print("mean =", arraymean(arr, arr_size))
print("median =", arraymedian(arr, arr_size))