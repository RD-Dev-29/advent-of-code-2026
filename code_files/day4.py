from day_starter import DayStarter


class AdventDay4:

    def __init__(self):
        self.data = [x for x in DayStarter(4).split()]
        self._process_data()
        self.part1 = 0
        self.part2 = 0

    def _process_data(self):
        pass

    def min_patterns(self, part=1):
        if part == 1:
            codes = self.data
        else:
            codes = [''.join(self.data)]
        for code in codes:
            for base in range(1, len(code) + 1):
                valid = True
                claimed = {i: None for i in range(base)}
                for i, char in enumerate(code):
                    if char == '?':
                        continue
                    elif not claimed[i % base]:
                        claimed[i % base] = char
                    elif claimed[i % base] != char:
                        valid = False
                        break
                if valid and part == 1:
                    self.part1 += base
                    break
                if valid and part == 2:
                    self.part2 += base
                    break


if __name__ == '__main__':
    day4 = AdventDay4()
    day4.min_patterns()
    day4.min_patterns(2)
    print(day4.part1, day4.part2)
