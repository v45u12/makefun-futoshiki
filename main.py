import os
import sys


def solve_one(n, grid, less):
    # less[a] = cells that must be greater than a; greater[a] = cells smaller than a
    total = n * n
    greater = [[] for _ in range(total)]
    for a, b in less:
        greater[b].append(a)

    # Static bounds from inequality chains: a cell below a chain of k cells
    # is at most n-k, above a chain of k cells at least k+1.
    lo = [1] * total
    hi = [n] * total
    for _ in range(n):
        changed = False
        for a, b in less:
            if lo[b] < lo[a] + 1:
                lo[b] = lo[a] + 1
                changed = True
            if hi[a] > hi[b] - 1:
                hi[a] = hi[b] - 1
                changed = True
        if not changed:
            break

    cells = [grid[r][c] for r in range(n) for c in range(n)]
    row_mask = [0] * n
    col_mask = [0] * n
    for idx, v in enumerate(cells):
        if v:
            row_mask[idx // n] |= 1 << v
            col_mask[idx % n] |= 1 << v
    full = (1 << (n + 1)) - 2  # bits 1..n

    sys.setrecursionlimit(10000)

    def candidates(idx):
        r, c = divmod(idx, n)
        mask = full & ~row_mask[r] & ~col_mask[c]
        # respect static bounds
        mask &= ((1 << (hi[idx] + 1)) - 1) ^ ((1 << lo[idx]) - 1)
        for other in greater[idx]:  # other < idx
            v = cells[other]
            if v:
                mask &= ~((1 << (v + 1)) - 1)
        for other in less_map[idx]:  # idx < other
            v = cells[other]
            if v:
                mask &= (1 << v) - 1
        return mask

    less_map = [[] for _ in range(total)]
    for a, b in less:
        less_map[a].append(b)

    def search(filled):
        if filled == total:
            return True
        best, best_mask, best_count = -1, 0, n + 1
        for idx in range(total):
            if cells[idx] == 0:
                mask = candidates(idx)
                count = mask.bit_count()
                if count == 0:
                    return False
                if count < best_count:
                    best, best_mask, best_count = idx, mask, count
                    if count == 1:
                        break
        r, c = divmod(best, n)
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask ^= bit
            v = bit.bit_length() - 1
            cells[best] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(filled + 1):
                return True
            cells[best] = 0
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
        return False

    filled = sum(1 for v in cells if v)
    search(filled)
    return [" ".join(str(cells[r * n + c]) for c in range(n)) for r in range(n)]


def process(text):
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n, k = nums[pos], nums[pos + 1]
        pos += 2
        grid = []
        for _r in range(n):
            grid.append(nums[pos:pos + n])
            pos += n
        less = []
        for _i in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            less.append((r1 * n + c1, r2 * n + c2))
        out.extend(solve_one(n, grid, less))
    return "\n".join(out) + "\n"


def main():
    if os.path.isdir("/input"):
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), encoding="utf-8") as f:
                    result = process(f.read())
                path = os.path.join("/output", name[:-3] + ".out")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(result)
                os.chmod(path, 0o644)
            return
    sys.stdout.write(process(sys.stdin.read()))


if __name__ == "__main__":
    main()
