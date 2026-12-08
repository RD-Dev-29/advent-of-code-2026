from day_starter import DayStarter
from collections import defaultdict


class AdventDay6:

    def __init__(self):
        self.data = [x for x in DayStarter(6).split()]
        self._process_data()
        self.part1 = 0
        self.part2 = 0

    def _process_data(self):
        """Established the grid network to traverse through,
        identifying which bulbs are corners or edges,
        and the side length of the square."""
        self.light_connections = defaultdict(set)
        self.bulb_locations = defaultdict(set)

        for con_list in self.data:
            x = int(con_list.split('-')[0])
            others = [int(x) for x in con_list.split('-')[1].split(',')]
            for y in others:
                self.light_connections[x].add(y)
                self.light_connections[y].add(x)
        for k, v in self.light_connections.items():
            if len(v) == 2:
                self.bulb_locations['corners'].add(k)
            elif len(v) == 3:
                self.bulb_locations['edges'].add(k)
            elif len(v) == 4:
                self.bulb_locations['inter'].add(k)
            else:
                raise Exception('Bulb not fully connected!', k)
        self.n = int(len(self.light_connections) ** .5)

    def determine_center(self):
        """Any center should be (n - 1) moves away from any corner.
        So dfs 40 units away from all corners and the center should be
        a single point in union of those sets."""
        def dfs(goal, depth, current: set, seen: set):
            if depth == goal:
                return current
            new_bulbs = set()
            for bulb in current:
                for neighbor in self.light_connections[bulb]:
                    if neighbor not in seen:
                        new_bulbs.add(neighbor)
                        seen.add(neighbor)
            return dfs(goal, depth + 1, new_bulbs, seen)

        center_dist_away = [dfs(self.n - 1, 0, set([x]), set([x]))
                            for x in self.bulb_locations['corners']]
        self.part1 = center_dist_away[0]
        for x in center_dist_away[1:]:
            self.part1 = self.part1.intersection(x)

    def determine_2026_location(self):
        """Defines a (x, y) labeling based arbitrarily on a corner.
        We then check all orientations by flipping, rotating, etc
        until we have equivalent relationships.
        We then determine 2026 location by applying the translation
        necessary from our arbitrary system to the given mapping."""
        key_ids = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

        def build_up_and_label(start):
            """Expands out horizontally and vertically from a corner.
            From there, any node which has two prior labels (moving
            diagonally) can be filled by taking the max of x and y
            coordinates from the two prior known connected values."""
            edges_and_corners = self.bulb_locations['corners'].union(
                self.bulb_locations['edges'])
            seen = set([start])
            labels = {start: (0, 0)}

            horizontal = True
            for edge in self.light_connections[start]:
                cur = edge
                prior = (0, 0)
                while True:
                    labels[cur] = (prior[0] + horizontal,
                                   prior[1] + (not horizontal))
                    prior = labels[cur]
                    seen.add(cur)
                    if cur in self.bulb_locations['corners']:
                        break
                    cur = [x for x in self.light_connections[cur]
                           if x in edges_and_corners
                           and x not in seen][0]
                horizontal = False
            left_to_map = set([x for x in self.light_connections
                               if x not in seen])

            while left_to_map:
                # this is very inefficient but it works
                found = set()
                for x in left_to_map:
                    if len(self.light_connections[x].intersection(seen)) == 2:
                        prior_1, prior_2 = [
                            labels[y] for y in
                            self.light_connections[x].intersection(seen)
                            ]
                        labels[x] = (max(prior_1[0], prior_2[0]),
                                     max(prior_1[1], prior_2[1]))
                        found.add(x)
                left_to_map -= found
                seen = seen.union(found)
            return labels

        mapping = build_up_and_label(
            [x for x in self.bulb_locations['corners']][2])

        # testing all orientations until the matching one is found.
        # we can then determing 2026's coordindates by translating.
        for _ in range(2):
            for k, v in mapping.items():
                mapping[k] = (v[1], v[0])
            for __ in range(2):
                for k, v in mapping.items():
                    mapping[k] = (v[0], v[-1])
                for ___ in range(4):
                    for k, v in mapping.items():
                        mapping[k] = (v[1], -v[0])
                    if (mapping[1][0] - mapping[2][0] ==
                        key_ids[1][0] - key_ids[2][0]) and \
                        (mapping[1][1] - mapping[2][1] ==
                         key_ids[1][1] - key_ids[2][1]):
                        self.part2 = (
                            mapping[2026][0] + (key_ids[1][0] - mapping[1][0]),
                            mapping[2026][1] + (key_ids[1][1] - mapping[1][1]))
                        return


if __name__ == '__main__':
    day6 = AdventDay6()
    day6.determine_center()
    day6.determine_2026_location()
    print(day6.part1, day6.part2)
