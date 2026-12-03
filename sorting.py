"""Четыре алгоритма сортировки с общим правилом сравнения."""


def bubble_sort(result, before):
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if before(result[index + 1], result[index]):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break


def insertion_sort(result, before):
    for index in range(1, len(result)):
        value = result[index]
        position = index
        while position > 0 and before(value, result[position - 1]):
            result[position] = result[position - 1]
            position -= 1
        result[position] = value


def quick_sort(result, before):
    def sort(left, right):
        while left < right:
            pivot = result[(left + right) // 2]
            less, current, greater = left, left, right
            while current <= greater:
                if before(result[current], pivot):
                    result[less], result[current] = result[current], result[less]
                    less += 1
                    current += 1
                elif before(pivot, result[current]):
                    result[current], result[greater] = result[greater], result[current]
                    greater -= 1
                else:
                    current += 1

            if less - left < right - greater:
                sort(left, less - 1)
                left = greater + 1
            else:
                sort(greater + 1, right)
                right = less - 1

    sort(0, len(result) - 1)


def merge_sort(result, before):
    buffer = result.copy()

    def sort(start, stop):
        if stop - start < 2:
            return
        middle = (start + stop) // 2
        sort(start, middle)
        sort(middle, stop)

        left, right = start, middle
        for index in range(start, stop):
            if left < middle and (right == stop or not before(result[right], result[left])):
                buffer[index] = result[left]
                left += 1
            else:
                buffer[index] = result[right]
                right += 1
        for index in range(start, stop):
            result[index] = buffer[index]

    sort(0, len(result))


ALGORITHMS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "quick": quick_sort,
    "merge": merge_sort,
}


def sort_items(items, algorithm, key, descending=False):
    def before(left, right):
        if descending:
            return key(right) < key(left)
        return key(left) < key(right)

    result = list(items)
    ALGORITHMS[algorithm](result, before)
    return result
