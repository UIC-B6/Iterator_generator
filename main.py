# my_list = [1, 2, 3]
# my_iter = iter(my_list)

# print(next(my_iter))  # 1
# print(next(my_iter))  # 2
# print(next(my_iter))  # 3
# print(next(my_iter))  # StopIteration xatoligi!


# class MyNumbers:
#     def __init__(self):
#         self.num = 1

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.num <= 5:
#             current = self.num
#             self.num += 1
#             return current
#         else:
#             raise StopIteration

# # nums = MyNumbers()
# # for n in nums:
# #     print(n)
    
    
# nums = MyNumbers()
# print(next(nums))
# print(next(nums))
# print(next(nums))
# print(next(nums))
# print(next(nums))
# print(next(nums))


# map()

# def kvadrat(x):
#     return x**2


# a = map(kvadrat, [1, 2, 3, 4, 5])

# b = list(a)

# print(b)


# # filter()

# a = filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5])

# b = list(a)
# print(b)


# # zip()

# a = zip([1, 2, 3], [4, 5, 6, 7])
# b = list(a)
# print(b)


# # 1)

# class PrimeNumIterator:
#     def __init__(self, n):
#         self.num = 1
#         self.n = n

#     def __iter__(self):
#         return self

#     @staticmethod
#     def is_prime(number):
#         if number < 2:
#             return False
#         for i in range(2, int(number ** 0.5) + 1):
#             if number % i == 0:
#                 return False
#         return True

#     def __next__(self):
#         while self.num < self.n:
#             number = self.num
#             self.num += 1
#             if self.is_prime(number):
#                 return number
            
#             else:
#                 continue
#         raise StopIteration




# prime_iterator = PrimeNumIterator(100)

# for i in prime_iterator:
#     print(i)
# print(prime_iterator)










# # 2)



# class UpperLetter:
    
#     def __init__(self, text):
#         self.index = 0
#         self.text = text

#     def __iter__(self): 
#         return self
#     @staticmethod
#     def is_upper(letter):
#         return letter.isupper()
    
#     def __next__(self):
#         while self.index < len(self.text):
#             letter = self.text[self.index]
#             if self.is_upper(letter):
#                 self.index += 1
#                 return letter
            
#         raise StopIteration
    
    
# text = "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz"

# upper_iterator = UpperLetter(text)

# # a = iter(upper_iterator)
# # print(a)

# for i in upper_iterator:
#     print(i, end=" ")
            
   
            
            
        
    

  
  
  
  
  
  
  
  
  
  
  
                
# # 3)

# class FibNums:
#     def __init__(self,n):
#         self.fib = 0
#         self.n = n
#         self.counter = 0

#     def __iter__(self):
#         return self
        
#     @staticmethod
#     def is_fibonacci(n):
#         if n < 0:
#             return False

#         def is_perfect_square(x):
#             s = int(x ** 0.5)
#             return s * s == x

#         return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)

#     def __next__(self):
#         if self.n > self.counter:
#             while self.is_fibonacci(self.fib) == False:
#                 self.fib += 1
#             self.fib += 1
#             self.counter += 1
#             return self.fib - 1
#         else:
#             raise StopIteration


# fib1 = FibNums(10)
# for i in fib1:
#     print(i)








# def my_generator():
#     yield 1
#     yield 2
#     yield 3

# gen = my_generator()
# print(next(gen))  
# print(next(gen))  
# print(next(gen))  




# def countdown(n):
#     while n > 0:
#         yield n
#         n -= 1

# for num in countdown(5):
#     print(num)
