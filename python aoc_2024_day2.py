def is_safe(report):
    diffs = [report[i+1] - report[i] for i in range(len(report)-1)]
    all_increasing = all(1 <= d <= 3 for d in diffs)
    all_decreasing = all(-3 <= d <= -1 for d in diffs)
    return all_increasing or all_decreasing


def is_safe_with_dampener(report):
    if is_safe(report):
        return True
    for i in range(len(report)):
        modified = report[:i] + report[i+1:]
        if is_safe(modified):
            return True
    return False


def solve(input_text):
    reports = []
    for line in input_text.strip().split('\n'):
        reports.append(list(map(int, line.split())))

    part1 = sum(1 for r in reports if is_safe(r))
    part2 = sum(1 for r in reports if is_safe_with_dampener(r))

    print(f"Part 1 - Safe reports: {part1}")
    print(f"Part 2 - Safe reports with Problem Dampener: {part2}")


example = """
paste your input
"""

print("=== Example Input ===")
solve(example)


