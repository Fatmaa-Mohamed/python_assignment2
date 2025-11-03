class CustomRange:
    def __init__(self, start, stop=None, step=1):
        if stop is None:
            start, stop = 0, start
        if step == 0:
            raise ValueError("step must not be zero")
        self.start = float(start)
        self.stop = float(stop)
        self.step = float(step)
        self._current = self.start

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0 and self._current >= self.stop:
            raise StopIteration
        if self.step < 0 and self._current <= self.stop:
            raise StopIteration
        val = self._current
        self._current += self.step
        return round(val, 10)

    def reset(self):
        self._current = self.start


class EvenNumbers:
    def __init__(self, start, stop):
        self.start = int(start)
        self.stop = int(stop)
        self._current = self.start if self.start % 2 == 0 else self.start + 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._current >= self.stop:
            raise StopIteration
        val = self._current
        self._current += 2
        return val


if __name__ == "__main__":
    print("Custom Range 0 to 10:")
    for num in CustomRange(10):
        print(num, end=" ")

    print("\n\nCustom Range 10 to 0, step -2:")
    for num in CustomRange(10, -10, -2):
        print(num, end=" ")

    print("\n\nEven Numbers 1 to 20:")
    for num in EvenNumbers(1, 20):
        print(num, end=" ")

    print("\n\nTest Reset:")
    reset = CustomRange(3)
    for num in reset:
        print(num, end=" ")
    print()
    reset.reset()
    for num in reset:
        print(num, end=" ")