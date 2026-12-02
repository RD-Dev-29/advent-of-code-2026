from day_starter import DayStarter
from collections import defaultdict


class AdventDay1:

    def __init__(self):
        self.data = [x for x in DayStarter(1).split()]
        self.part1 = 1
        self.part2 = 1

    def count_occurances(self):
        counts = defaultdict(int)
        for item in self.data:
            counts[item] += 1

        ordering = sorted([(v, int(k)) for k, v in counts.items()])

        for v, k in ordering[-3:]:
            self.part1 *= k

        for v, k in ordering[:3]:
            self.part2 *= k


if __name__ == '__main__':
    day1 = AdventDay1()
    day1.count_occurances()
    print(day1.part1, day1.part2)
