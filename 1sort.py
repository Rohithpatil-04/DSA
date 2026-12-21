def merge_sort(arr: list[int]) -> list[int]:
    """Sorts a list of integers in ascending order using Merge Sort."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return _merge(left_half, right_half)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Merges two sorted lists into a single sorted list."""
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Append remaining elements from either half
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


def main() -> None:
    try:
        user_input = input("Enter numbers separated by spaces: ").strip()
        if not user_input:
            print("No numbers entered.")
            return

        numbers = [int(num) for num in user_input.split()]
        sorted_numbers = merge_sort(numbers)

        print(f"Original list: {numbers}")
        print(f"Sorted list:   {sorted_numbers}")
    except ValueError:
        print("Invalid input. Please enter valid integers separated by spaces.")


if __name__ == "__main__":
    main()
