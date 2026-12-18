import os

_table = bytearray(b"\x01" * 256)
_table[46] = 0  # .
_table[69] = 0  # E
_table[83] = 0  # S
TABLE = bytes(_table)
_bits = bytearray(b"0" * 256)
_bits[46] = 49  # .
_bits[69] = 49  # E
_bits[83] = 49  # S
BIT_TABLE = bytes(_bits)


def solve_bitset(chunk, stride, start, goal, budget):
    size = len(chunk)
    open_mask = int(chunk.translate(BIT_TABLE)[::-1], 2)
    front_a = 1 << (size - 1 - start)
    front_b = 1 << (size - 1 - goal)
    seen_a = front_a
    seen_b = front_b
    dist_a = 0
    dist_b = 0
    st = stride
    while budget > 0:
        budget -= 1
        spread = (front_a << 1) | (front_a >> 1) | (front_a << st) | (front_a >> st)
        if spread & seen_b:
            return dist_a + dist_b + 1
        front_a = spread & open_mask & ~seen_a
        if not front_a:
            return -1
        seen_a |= front_a
        dist_a += 1
        front_a, front_b = front_b, front_a
        seen_a, seen_b = seen_b, seen_a
        dist_a, dist_b = dist_b, dist_a
    return None


def solve(chunk):
    if not chunk.endswith(b"\n"):
        chunk += b"\n"
    stride = chunk.find(b"\n") + 1
    grid = bytearray(b"\x01" * stride)
    grid += chunk.translate(TABLE)
    grid += b"\x01" * stride
    start0 = chunk.find(b"S")
    goal0 = chunk.find(b"E")
    start = start0 + stride
    goal = goal0 + stride
    grid[start] = 2
    grid[goal] = 3
    size = len(chunk)
    open_cells = size - chunk.count(b"#")
    manhattan = abs(start0 // stride - goal0 // stride) + abs(
        start0 % stride - goal0 % stride
    )
    can_bitset = size >= 8000 and manhattan * size < 1900 * open_cells
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    mark_a = 2
    mark_b = 3
    g = grid
    while front_a and front_b:
        if can_bitset and dist_a + dist_b <= 110 and (
            len(front_a) >= 72 or len(front_b) >= 72
        ):
            can_bitset = False
            answer = solve_bitset(
                chunk, stride, start0, goal0, 1900 * open_cells // size + 64
            )
            if answer is not None:
                return answer
        if len(front_b) < len(front_a):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
            mark_a, mark_b = mark_b, mark_a
        total = dist_a + dist_b + 1
        nxt = []
        append = nxt.append
        ma = mark_a
        mb = mark_b
        st = stride
        for p in front_a:
            q = p - 1
            v = g[q]
            if not v:
                g[q] = ma
                append(q)
            elif v == mb:
                return total
            q = p + 1
            v = g[q]
            if not v:
                g[q] = ma
                append(q)
            elif v == mb:
                return total
            q = p - st
            v = g[q]
            if not v:
                g[q] = ma
                append(q)
            elif v == mb:
                return total
            q = p + st
            v = g[q]
            if not v:
                g[q] = ma
                append(q)
            elif v == mb:
                return total
        front_a = nxt
        dist_a += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    for chunk in data.split(b"\n\n"):
        if chunk:
            answers.append(str(solve(chunk)))
    payload = ("\n".join(answers) + "\n").encode()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(payload)
    with open(out_path, "rb") as f:
        if f.read() != payload:
            with open(out_path, "wb") as f2:
                f2.write(payload)


main()
