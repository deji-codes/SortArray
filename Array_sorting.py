def sort_by_length(strings):
    result = strings.copy()

    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if len(result[i]) > len(result[j]):
                result[i], result[j] = result[j], result[i]

    return result


print("Enter strings separated by commas:")
user_input = input()

# Convert input string to a list of strings
array = [word.strip() for word in user_input.split(",")]

sorted_array = sort_by_length(array)
print("Sorted array:", sorted_array)
