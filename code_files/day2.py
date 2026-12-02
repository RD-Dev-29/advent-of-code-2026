from day_starter import DayStarter


class AdventDay2:

    def __init__(self):
        self.data = [x for x in DayStarter(2).split()]
        self.pattern = 'roygbv'
        self.n = len(self.pattern)
        self.furthest = {self.pattern[-i]: 1 + i for i in range(self.n)}
        self.step_pairs = {}
        self._process_data()
        self.part1 = 0
        self.part2 = 0

    def _process_data(self):
        self.data = 'r' + self.data[0]
        for i in range(self.n):
            for j in range(1, self.n + 1):
                self.step_pairs[
                    f'{self.pattern[i]}{self.pattern[(i + j) % self.n]}'] = j

    def count_jumps(self):
        for i in range(len(self.data) - 1):
            self.part1 += self.step_pairs[self.data[i:i+2]]

    def sort_and_count(self):
        sorted_data = ''.join(
            sorted(self.data, key=lambda x: self.furthest[x]))
        for i in range(len(sorted_data) - 1):
            self.part2 += self.step_pairs[sorted_data[i: i + 2]]


if __name__ == '__main__':
    day2 = AdventDay2()
    day2.count_jumps()
    day2.sort_and_count()
    print(day2.part1, day2.part2)
