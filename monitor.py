import psutil
import platform
import time


class SystemMonitor:

    def __init__(self):

        self.cpu_history = []
        self.freq_history = []

        self.max_cpu = 0
        self.max_freq = 0

    def get_system_info(self):

        return {
            "processor": platform.processor(),
            "cores": psutil.cpu_count(False),
            "threads": psutil.cpu_count(True)
        }

    def get_cpu_usage(self):

        usage = psutil.cpu_percent(
            interval=None,
            percpu=True
        )

        total = sum(usage) / len(usage)

        self.cpu_history.append(total)

        self.max_cpu = max(
            self.max_cpu,
            total
        )

        return usage

    def get_total_cpu(self):

        return psutil.cpu_percent()

    def get_memory(self):

        memory = psutil.virtual_memory()

        return {
            "used": memory.used,
            "total": memory.total,
            "percent": memory.percent
        }

    def get_frequency(self):

        freq = psutil.cpu_freq()

        if freq:

            self.freq_history.append(
                freq.current
            )

            self.max_freq = max(
                self.max_freq,
                freq.current
            )

            return freq.current

        return 0

    def get_uptime(self):

        return time.time() - psutil.boot_time()

    def get_stats(self):

        avg_cpu = 0

        if self.cpu_history:
            avg_cpu = (
                sum(self.cpu_history)
                / len(self.cpu_history)
            )

        avg_freq = 0

        if self.freq_history:
            avg_freq = (
                sum(self.freq_history)
                / len(self.freq_history)
            )

        return {
            "max_cpu": self.max_cpu,
            "avg_cpu": avg_cpu,
            "max_freq": self.max_freq,
            "avg_freq": avg_freq
        }