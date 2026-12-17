import gc
import os
from _bisect import bisect_left


def lis_int(it):
    bl = bisect_left
    t0 = next(it)
    for x in it:
        if x <= t0:
            t0 = x
        else:
            tails = [t0, x]
            break
    else:
        return 1

    append = tails.append
    while True:
        lim = 4
        misses = 0
        last = tails[-1]
        prev_last = tails[-2]
        for x in it:
            if x > last:
                append(x)
                prev_last = last
                last = x
                misses = 0
                lim = 24
            elif x > prev_last:
                tails[-1] = x
                last = x
                misses = 0
            else:
                tails[bl(tails, x)] = x
                prev_last = tails[-2]
                misses += 1
                if misses == lim:
                    break
        else:
            return len(tails)

        try:
            for x in it:
                tails[bl(tails, x)] = x
            return len(tails)
        except IndexError:
            append(x)


def lis_bytes(it):
    bl = bisect_left
    t0 = next(it)
    for x in it:
        if x <= t0:
            t0 = x
        else:
            tails = [t0, x]
            break
    else:
        return 1

    append = tails.append
    while True:
        lim = 4
        misses = 0
        last = tails[-1]
        prev_last = tails[-2]
        for x in it:
            if x > last:
                append(x)
                prev_last = last
                last = x
                misses = 0
                lim = 24
            elif x > prev_last:
                tails[-1] = x
                last = x
                misses = 0
            else:
                tails[bl(tails, x)] = x
                prev_last = tails[-2]
                misses += 1
                if misses == lim:
                    break
        else:
            return len(tails)

        try:
            for x in it:
                tails[bl(tails, x)] = x
            return len(tails)
        except IndexError:
            append(x)


def lis_int_capped(it, max_lis):
    bl = bisect_left
    tails = []
    append = tails.append
    while True:
        try:
            for x in it:
                tails[bl(tails, x)] = x
            return len(tails)
        except IndexError:
            append(x)
            if len(tails) == max_lis:
                return max_lis


def lis_bytes_capped(it, max_lis):
    bl = bisect_left
    tails = []
    append = tails.append
    while True:
        try:
            for x in it:
                tails[bl(tails, x)] = x
            return len(tails)
        except IndexError:
            append(x)
            if len(tails) == max_lis:
                return max_lis


def main():
    gc.disable()
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return

    with open(os.path.join(in_dir, in_name), "rb") as f:
        raw = f.read()

    lines = raw.split(b"\n")
    k = int(lines[0])
    solve_int = lis_int
    solve_byt = lis_bytes
    solve_int_cap = lis_int_capped
    solve_byt_cap = lis_bytes_capped
    out = [None] * k
    for i in range(k):
        line = lines[i + 1]
        sp = line.find(b" ")
        n = int(line[:sp])
        if n <= 2:
            if n == 1:
                out[i] = "1"
            else:
                sp2 = line.find(b" ", sp + 1)
                out[i] = "2" if int(line[sp + 1:sp2]) < int(line[sp2 + 1:]) else "1"
            continue

        d1, rem = divmod(len(line) - sp, n)
        if (
            rem == 0
            and d1 > 1
            and line[sp + d1] == 32
            and line[sp + (n >> 1) * d1] == 32
            and line.count(b" ") == n
            and line[sp + d1::d1] == b" " * (n - 1)
        ):
            is_neg = line[sp + 1] == 45
            if (
                (not is_neg and line.find(b"-", sp + 1) == -1)
                or (
                    is_neg
                    and d1 > 2
                    and line.count(b"-", sp + 1) == n
                    and line[sp + 1::d1] == b"-" * n
                )
            ):
                if (not is_neg and d1 == 2) or (is_neg and d1 == 3):
                    digits = line[sp + d1 - 1::d1]
                    if is_neg:
                        digits = digits[::-1]
                    lo = min(digits)
                    hi = max(digits)
                    if lo == hi:
                        out[i] = "1"
                    elif hi - lo == 1:
                        out[i] = "2" if digits.find(hi, digits.find(lo) + 1) != -1 else "1"
                    else:
                        out[i] = str(solve_int_cap(iter(digits), hi - lo + 1))
                    continue

                d = d1 - 1
                t0 = line[sp + 1:sp + d1]
                q1 = sp + 1 + (n >> 2) * d1
                q2 = sp + 1 + (n >> 1) * d1
                q3 = sp + 1 + ((n * 3) >> 2) * d1
                t1 = line[q1:q1 + d]
                t2 = line[q2:q2 + d]
                t3 = line[q3:q3 + d]
                t4 = line[len(line) - d:]
                cp_len = 0
                while (
                    cp_len < d
                    and t0[cp_len] == t1[cp_len] == t2[cp_len] == t3[cp_len] == t4[cp_len]
                ):
                    cp_len += 1
                rem_d = d - cp_len
                if rem_d == 0:
                    if line.count(b" " + t0, sp) == n:
                        out[i] = "1"
                        continue
                    cp_len = d - 1
                    rem_d = 1
                if rem_d == 1:
                    if line.count(b" " + t0[:cp_len], sp) == n:
                        digits = line[sp + d1 - 1::d1]
                        if is_neg:
                            digits = digits[::-1]
                        lo = min(digits)
                        hi = max(digits)
                        if lo == hi:
                            out[i] = "1"
                        elif hi - lo == 1:
                            out[i] = "2" if digits.find(hi, digits.find(lo) + 1) != -1 else "1"
                        else:
                            out[i] = str(solve_int_cap(iter(digits), hi - lo + 1))
                        continue
                if cp_len >= 2:
                    toks = line.split(b" " + t0[:cp_len])
                    if len(toks) == n + 1:
                        if is_neg:
                            toks.reverse()
                            toks.pop()
                            if rem_d == 2 and n > 200:
                                lo = min(toks)
                                hi = max(toks)
                                if lo == hi:
                                    out[i] = "1"
                                else:
                                    out[i] = str(solve_byt_cap(iter(toks), int(hi) - int(lo) + 1))
                            else:
                                out[i] = str(solve_byt(iter(toks)))
                        else:
                            if rem_d == 2 and n > 200:
                                toks[0] = toks[1]
                                lo = min(toks)
                                hi = max(toks)
                                if lo == hi:
                                    out[i] = "1"
                                else:
                                    it = iter(toks)
                                    next(it)
                                    out[i] = str(solve_byt_cap(it, int(hi) - int(lo) + 1))
                            else:
                                it = iter(toks)
                                next(it)
                                out[i] = str(solve_byt(it))
                        continue
                if is_neg:
                    toks = line.split()
                    toks.reverse()
                    toks.pop()
                    out[i] = str(solve_byt(iter(toks)))
                else:
                    it = iter(line.split())
                    next(it)
                    out[i] = str(solve_byt(it))
                continue

        it = map(int, line.split())
        next(it)
        out[i] = str(solve_int(it))

    out_path = os.path.join(out_dir, in_name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
