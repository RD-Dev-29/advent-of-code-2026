from day_starter import DayStarter


class AdventDay5:

    def __init__(self):
        self.data = [x for x in DayStarter(5).split()]
        self._process_data()
        self.part1 = 0
        self.part2 = 0

    def _process_data(self):
        pass

    def _press_result(self, cur_val, button_press, digit_limit=None):
        """A function to handle the current displayed value and
        the result of a button press. Originally reach 'res = '
        was a 'return ' and the bottum return statement was not necessary.

        Part Two required the additional step of verifying it did
        not exceed the given amount of digits.
        """
        if button_press == '[oct]':
            res = int(oct(cur_val)[2:])

        elif button_press == '[bksp]':
            res = cur_val // 10

        elif '*' in button_press:
            mult_val = int(button_press.split('*')[1].split(']')[0])
            res = cur_val * mult_val

        elif '/' in button_press:
            div_val = int(button_press.split('/')[1].split(']')[0])
            res = cur_val // div_val

        elif '->' in button_press:
            old = button_press.split('->')[0][1:]
            new = button_press.split('->')[1][:-1]
            res = int(str(cur_val).replace(old, new))

        else:
            appended = button_press[1:-1]
            res = int(str(cur_val) + appended)

        return cur_val if digit_limit and res >= 10 ** digit_limit else res

    def press_n_times(self, n):
        """Uses recursive logic to obtain all up to n press combinations.

        Since we start at 0 and have at least one multiplication, division, or
        backspace as an option. Pressing any of those as the first move
        simulates having n - 1 presses instead of n since the value
        is not changed. A similar argument can be made for n-2, ..., 1 press.
        """
        n_press_results = set()

        def process_n_presses(results: set, n, val):
            """recursive approach to say if we've used all n presses,
            we are ready to add the current value to our results set,
            otherwise use all buttons with the current value as the
            next nth press."""
            if n == 0:
                results.add(val)
                return
            for button in self.data:
                process_n_presses(
                    results, n - 1, self._press_result(val, button)
                )

        process_n_presses(n_press_results, n, 0)
        self.part1 = sum(n_press_results)

    def all_solutions_up_to(self, digits):
        """Uses a stack and an explored set to build up all possible results.
        Each value in the to_explore will be tested against each button press.
        Results which have already been seen will be passed over,
        new results will be added to the stack.

        Args:
            - digits: How many digits the outputs are allowed to be
            before overflowing would occur."""
        explored_values = set()
        to_explore_values = set([0])
        while to_explore_values:
            cur = to_explore_values.pop()
            explored_values.add(cur)

            for button in self.data:
                res = self._press_result(cur, button, digits)
                if res not in explored_values:
                    to_explore_values.add(res)
        self.part2 = sum(explored_values)


if __name__ == '__main__':
    day5 = AdventDay5()
    day5.press_n_times(3)
    day5.all_solutions_up_to(4)
    print(day5.part1, day5.part2)
