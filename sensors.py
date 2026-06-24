import psutil


class SensorManager:

    def __init__(self):

        self.max_temp = 0
        self.min_temp = 999

    def get_temperatures(self):

        try:

            temps = psutil.sensors_temperatures()

            if not temps:
                return []

            result = []

            for sensor in temps:

                for item in temps[sensor]:

                    value = item.current

                    self.max_temp = max(
                        self.max_temp,
                        value
                    )

                    self.min_temp = min(
                        self.min_temp,
                        value
                    )

                    result.append(
                        {
                            "name": item.label,
                            "temp": value
                        }
                    )

            return result

        except Exception:

            return []

    def get_temperature_stats(self):

        return {
            "max": self.max_temp,
            "min": self.min_temp
        }