def quick_sort(arr: list[int], low: int, high: int) -> None:
    """Sorts a list of integers in-place using Quick Sort."""
    if low < high:
        pivot_index = _partition(arr, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)


def _partition(arr: list[int], low: int, high: int) -> int:
    """Partitions the array around a pivot element and returns its final index."""
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def main() -> None:
    try:
        user_input = input("Enter numbers separated by spaces: ").strip()
        if not user_input:
            print("No numbers entered.")
            return

        numbers = [int(num) for num in user_input.split()]
        print(f"Original list: {numbers}")

        quick_sort(numbers, 0, len(numbers) - 1)
        print(f"Sorted list:   {numbers}")
    except ValueError:
        print("Invalid input. Please enter valid integers separated by spaces.")


if __name__ == "__main__":
    main()
