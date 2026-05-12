def lcs_length(A: list[int], B: list[int]):
    n, m = len(A), len(B)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if A[i - 1] == B[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp


def number_of_lcs(A: list[int], B: list[int]) -> int:
    dp = lcs_length(A, B)
    return dp[-1][-1]


def backtrack_lcs(A, B, dp, i, j):
    if i == 0 or j == 0:
        return {()}
    if A[i - 1] == B[j - 1]:
        return {sub + (A[i - 1],) for sub in backtrack_lcs(A, B, dp, i - 1, j - 1)}
    else:
        subseqs = set()
        if dp[i - 1][j] == dp[i][j]:
            subseqs |= backtrack_lcs(A, B, dp, i - 1, j)
        if dp[i][j - 1] == dp[i][j]:
            subseqs |= backtrack_lcs(A, B, dp, i, j - 1)
        return subseqs


def all_lcs(A: list[int], B: list[int], teta: int) -> list[list[int]]:
    dp = lcs_length(A, B)
    lcs_set = list(backtrack_lcs(A, B, dp, len(A), len(B)))
    return [list(seq) for seq in sorted(lcs_set)[:teta]] * (dp[-1][-1] // len(lcs_set))


def all_unique_lcs(A: list[int], B: list[int], teta: int) -> list[list[int]]:
    lcs_sequences = all_lcs(A, B, teta)
    unique_lcs = []
    seen = set()
    for seq in lcs_sequences:
        tuple_seq = tuple(seq)
        if tuple_seq not in seen:
            seen.add(tuple_seq)
            unique_lcs.append(seq)
    return unique_lcs[:teta]


def length_of_lis(A: list[int], C: list[int]) -> int:
    filtered_A = [A[i] for i in range(len(A)) if C[i] == 1]
    n = len(filtered_A)
    if n == 0:
        return 0
    lis = [1] * n
    for i in range(n):
        for j in range(i):
            if filtered_A[j] < filtered_A[i]:
                lis[i] = max(lis[i], lis[j] + 1)
    return max(lis)


def number_of_lis(A: list[int], C: list[int]) -> int:
    filtered_A = [A[i] for i in range(len(A)) if C[i] == 1]
    n = len(filtered_A)
    if n == 0:
        return 0
    lis = [1] * n
    count = [1] * n
    for i in range(n):
        for j in range(i):
            if filtered_A[j] < filtered_A[i]:
                if lis[j] + 1 > lis[i]:
                    lis[i] = lis[j] + 1
                    count[i] = count[j]
                elif lis[j] + 1 == lis[i]:
                    count[i] += count[j]
    max_length = max(lis)
    return sum(count[i] for i in range(n) if lis[i] == max_length)


def all_lis(A: list[int], C: list[int], teta: int) -> list[list[int]]:
    filtered_A = [A[i] for i in range(len(A)) if C[i] == 1]
    n = len(filtered_A)
    if n == 0:
        return []

    lis_length = length_of_lis(A, C)

    def backtrack(i, current):
        if len(current) == lis_length:
            result.append(current[:])
            return
        for j in range(i, n):
            if not current or current[-1] < filtered_A[j]:
                backtrack(j + 1, current + [filtered_A[j]])

    result = []
    backtrack(0, [])
    return sorted(result)[:teta]


def all_unique_lis(A: list[int], C: list[int], teta: int) -> list[list[int]]:
    unique_lis = []
    seen = set()
    for seq in all_lis(A, C, teta):
        tuple_seq = tuple(seq)
        if tuple_seq not in seen:
            seen.add(tuple_seq)
            unique_lis.append(seq)
    return unique_lis[:teta]


if __name__ == '__main__':
    A = [3, 4, 2, 1, 3, 5]
    B = [1, 2, 4, 2, 2]
    print("Number of LCS:", number_of_lcs(A, B))
    print("All LCS:", all_lcs(A, B, 10))
    print("All Unique LCS:", all_unique_lcs(A, B, 10))
    print()
    print()
    A = [3, 4, 2, 1, 3, 5]
    B = [6, -3, 8]
    print("Number of LCS:", number_of_lcs(A, B))
    print("All LCS:", all_lcs(A, B, 10))
    print("All Unique LCS:", all_unique_lcs(A, B, 10))
    print()
    print()

    A = [-5, 4, 5, 3, 6, 7, 9, 61]
    C = [1, 1, 1, 1, 0, 0, 1, 1]
    print("Length of LIS:", length_of_lis(A, C))
    print("Number of LIS:", number_of_lis(A, C))
    print("All LIS:", all_lis(A, C, 10))
    print("All Unique LIS:", all_unique_lis(A, C, 10))
    print()
    print()

    A = [3, 10, 5, 11, 7, 5, 7, 100]
    C = [0, 1, 1, 1, 1, 1, 1, 0]
    print("Length of LIS:", length_of_lis(A, C))
    print("Number of LIS:", number_of_lis(A, C))
    print("All LIS:", all_lis(A, C, 10))
    print("All Unique LIS:", all_unique_lis(A, C, 10))
