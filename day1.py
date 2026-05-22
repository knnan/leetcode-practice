class Solution:

	@staticmethod
	def print_all_subarr(arr):
		n = len(arr)
		for i in range(n):
			subarray = []
			for j in range(i,n):
				subarray.append(arr[j])
				print(subarray)

	@staticmethod
	def print_all_subarray_sum(arr):
		n = len(arr)
		for i in range(n):
			cur_sum = 0
			for j in range(i,n):
				cur_sum += arr[j]
				print(f"sum for => {arr[i:j+1]} = {cur_sum}")

	@staticmethod
	def print_all_prefix(arr):
		n = len(arr)
		prefix = []
		for i in range(n):
			prefix.append(i)
			print(prefix)

	@staticmethod
	def print_all_prefix_sum(arr):
		n = len(arr)
		prefix_sum = 0
		for i in range(n):
			prefix_sum += arr[i]
			print(f"prefix sum for {arr[:i+1]} = {prefix_sum}")


	@staticmethod
	def print_all_subarrays_of_lenght_k(arr,k):

		n = len(arr)

		for i in range(n):
			count = 0
			for j in range(i,n):
				count += 1
				if count == k:
					print(arr[i:j+1])

	@staticmethod
	def print_sum_of_subarrasy_lenth_k(arr,k):

		n = len(arr)

		for i in range(n):
			count = 0
			for j in range(i,n):
				count += 1
				if count == k:
					print(f"sum of {arr[i:j+1]} = {sum(arr[i:j+1])}")
		
	@staticmethod
	def print_min_sum_of_subarrays(arr):
		n = len(arr)
		min_sum = float("inf")
		min_sub_arr = []

		for i in range(n):
			cur_sum = 0
			for j in range(i,n):
				cur_sum += arr[j]
				if cur_sum < min_sum:
					min_sum = cur_sum
					min_sub_arr = arr[i:j+1]
		print(f"min_sub_arr:{min_sub_arr}, min_sum: {min_sum}")
		return {"min_sum":min_sum,"min_sub_arr":min_sub_arr}








test = Solution()

# test.print_all_subarr([1,2,3])
# test.print_all_subarray_sum([1,2,3])
# test.print_all_prefix([1,2,3])
# test.print_all_prefix_sum([1,2,3])
# test.print_all_subarrays_of_lenght_k([1,2,3],k=2)
# test.print_sum_of_subarrasy_lenth_k([1,2,3],k=2)
test.print_min_sum_of_subarrays([1,2,3])

