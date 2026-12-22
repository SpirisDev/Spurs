"""Descriptive statistics and dispersion measures."""
import math


class BasicStatistics:
    @staticmethod
    def _check_data(data):
        if len(data) == 0: raise ValueError("data must not be empty")
    def mean(self, data):
        self._check_data(data)
        return sum(data) / len(data)
    def median(self, data):
        self._check_data(data)
        ordered = sorted(data); n = len(ordered); mid = n // 2
        return ordered[mid] if n % 2 else (ordered[mid - 1] + ordered[mid]) / 2
    def mode(self, data):
        self._check_data(data)
        counts = {}
        for value in data: counts[value] = counts.get(value, 0) + 1
        highest = max(counts.values())
        return [value for value, count in counts.items() if count == highest]
    def data_range(self, data):
        self._check_data(data)
        return max(data) - min(data)
    def range_avg(self, data): return self.data_range(data) / 2
    def geo_mean(self, data):
        self._check_data(data)
        if any(value < 0 for value in data): raise ValueError("geometric mean requires non-negative values")
        if any(value == 0 for value in data): return 0
        return math.exp(sum(math.log(value) for value in data) / len(data))
    def harmonic_mean(self, data):
        self._check_data(data)
        if any(value == 0 for value in data): raise ValueError("harmonic mean is undefined for zero values")
        return len(data) / sum(1 / value for value in data)


class Dispersion:
    def __init__(self): self.b = BasicStatistics()
    def variance(self, data):
        self.b._check_data(data); mean = self.b.mean(data)
        return sum((value - mean) ** 2 for value in data) / len(data)
    def sample_variance(self, data):
        self.b._check_data(data)
        if len(data) < 2: raise ValueError("sample variance requires at least two values")
        mean = self.b.mean(data)
        return sum((value - mean) ** 2 for value in data) / (len(data) - 1)
    def std_deviation(self, data): return math.sqrt(self.variance(data))
    def sample_std_deviation(self, data): return math.sqrt(self.sample_variance(data))
