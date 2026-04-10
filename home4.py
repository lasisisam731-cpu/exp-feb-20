def tuple_product(t):
    """Calculate the product of all numbers in a tuple"""
    product = 1
    for num in t:
        product *= num
    return product


# Test with sample tuples
numbers_tuple = (2, 3, 4, 5)
result = tuple_product(numbers_tuple)
print(f"Tuple: {numbers_tuple}")
print(f"Product: {result}")

# Another example
numbers_tuple2 = (1, 2, 3, 4, 5)
result2 = tuple_product(numbers_tuple2)
print(f"\nTuple: {numbers_tuple2}")
print(f"Product: {result2}")
