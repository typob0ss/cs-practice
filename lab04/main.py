import sys
from stats import average_by_city, read_valid, warmest_city


lines = sys.stdin.read().splitlines()

non_empty_count = 0
for line in lines:
    if line.strip():
        non_empty_count += 1

valid_records = read_valid(lines)
skipped_count = non_empty_count - len(valid_records)

print(len(valid_records))
print(skipped_count)

if valid_records:
    best_city = warmest_city(valid_records)
    averages = average_by_city(valid_records)
    print(f"{averages[best_city]:.1f}")
