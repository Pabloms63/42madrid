def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k <= 0 or k > len(nums):
        return []
    resultado = []
    candidatos = []
    head = 0
    for i in range(len(nums)):
        if head < len(candidatos) and candidatos[head] <= i - k:
            head += 1
        while len(candidatos) > head and nums[candidatos[-1]] <= nums[i]:
            candidatos.pop()
        candidatos.append(i)
        if i >= k - 1:
            resultado.append(nums[candidatos[head]])
    return resultado

def main() -> int:
    print(sliding_window_maximum([1, 2, 3, 4, 5], 2))


if __name__ == "__main__":
    main()
