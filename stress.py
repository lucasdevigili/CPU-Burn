import math
import time
import psutil

from multiprocessing import Process


class StressWorker:

    def __init__(
        self,
        core,
        mode="loop",
        load=100,
        duration=None,
        run_time=None,
        sleep_time=None
    ):

        self.core = core
        self.mode = mode
        self.load = load
        self.duration = duration
        self.run_time = run_time
        self.sleep_time = sleep_time

    def loop(self):

        start = time.time()

        while True:

            if self.duration:

                if time.time() - start >= self.duration:
                    break

            self._apply_load()

    def _apply_load(self):

        busy = self.load / 100

        begin = time.perf_counter()

        while (time.perf_counter() - begin) < busy * 0.1:

            if self.mode == "loop":
                pass

            elif self.mode == "factorial":
                math.factorial(10000)

            elif self.mode == "sqrt":

                for i in range(1000):
                    math.sqrt(i)

            elif self.mode == "prime":

                n = 9973

                for i in range(2, int(n ** 0.5) + 1):
                    n % i

        sleep_time = (1 - busy) * 0.1

        if sleep_time > 0:
            time.sleep(sleep_time)

    def intermittent(self):

        start = time.time()

        while True:

            if self.duration:

                if time.time() - start >= self.duration:
                    break

            run_start = time.time()

            while (
                time.time() - run_start
                < self.run_time
            ):
                self._apply_load()

            time.sleep(self.sleep_time)


class StressManager:

    def __init__(self):

        self.processes = []

    def start(
        self,
        cores,
        mode,
        load,
        duration,
        intermittent,
        run_time,
        sleep_time
    ):

        self.stop()

        for core in cores:

            worker = StressWorker(
                core=core,
                mode=mode,
                load=load,
                duration=duration,
                run_time=run_time,
                sleep_time=sleep_time
            )

            target = (
                worker.intermittent
                if intermittent
                else worker.loop
            )

            process = Process(
                target=target
            )

            process.start()

            try:
                psutil.Process(
                    process.pid
                ).cpu_affinity([core])

            except Exception:
                pass

            self.processes.append(
                process
            )

    def stop(self):

        for process in self.processes:

            try:
                process.terminate()
                process.join(timeout=1)

            except Exception:
                pass

        self.processes.clear()