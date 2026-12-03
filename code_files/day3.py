from day_starter import DayStarter


class AdventDay3:

    def __init__(self):
        self.data = [x for x in DayStarter(3).split()]
        self._process_data()
        self.part1 = 0
        self.part2 = 0

    def _process_data(self):
        pass

    # def count_nice_squares(self):
    #     n, m = len(self.data), len(self.data[0])
    #     bounding_size = min(n, m)
    #     for k in range(1, bounding_size):
    #         for i in range(n - k):
    #             for j in range(m - k):
    #                 tl = self.data[i][j]
    #                 tr = self.data[i][j + k]
    #                 bl = self.data[i + k][j]
    #                 br = self.data[i + k][j + k]
    #                 if tl == tr == bl == br == '#':
    #                     self.part1 += 1

    def count_any_squares(self):
        """This function counts squares in any orientation by
        taking the side length k and partitioning it into all legs.
            1. Initially all right
            2. Right k - 1, down 1
            etc.
        which then is continued to find the other two corners relative
        to the starting (originally top left) corner.

        Ranges for i and j (the original top left of the square)
        are reduced to avoid index errors or out of bound squares.
        """
        n, m = len(self.data), len(self.data[0])
        bounding_size = min(n, m)
        for k in range(1, bounding_size):
            for s in range(k):
                for i in range(n - k):
                    for j in range(s, m - k + s):
                        start = self.data[i][j]
                        rd = self.data[i + s][j + k - s]
                        dl = self.data[i + k][j + k - 2*s]
                        lu = self.data[i + k - s][j - s]
                        if start == rd == dl == lu == '#':
                            self.part2 += 1
                            if s == 0:
                                self.part1 += 1


if __name__ == '__main__':
    day3 = AdventDay3()
    day3.count_any_squares()
    print(day3.part1, day3.part2)
