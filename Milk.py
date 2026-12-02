from datetime import datetime, timedelta
from itertools import count

SAFE_MIN_F = 32
SAFE_MAX_F = 40
NEAR_EXPIRATION_HOURS = 48

SHELF_LIFE_DAYS = {"whole": 14, "2%": 14, "1%": 14, "skim": 14, "cream": 21}


class Milk:
    _counter = count(1)

    def __init__(self, supplier, volume, temperature_f, pasteurized,
                 product_type="whole", production_date=None, date = datetime.now()):
        if volume <= 0:
            raise ValueError("Volume must be greater than zero.")
        if product_type not in SHELF_LIFE_DAYS:
            raise ValueError(f"Unknown product type: {product_type}")

        self.batch_id = f"B-{next(Milk._counter):04d}"
        self.supplier = supplier
        self.volume = volume
        self.temperature_f = temperature_f
        self.pasteurized = pasteurized
        self.product_type = product_type
        self.arrival_time = date
        self.production_date = production_date or self.arrival_time
        self.expiration_date = self.production_date + timedelta(
            days=SHELF_LIFE_DAYS[product_type])



    def temperature_ok(self):
        return SAFE_MIN_F <= self.temperature_f <= SAFE_MAX_F

    def warnings(self):
        problems = []
        if not self.temperature_ok():
            problems.append(f"Temperature {self.temperature_f}F is outside "
                            f"{SAFE_MIN_F}-{SAFE_MAX_F}F")
        if not self.pasteurized:
            problems.append("Not pasteurized")
        return problems

    def is_near_expiration(self, now=None):
        now = now or datetime.now()
        hours_left = (self.expiration_date - now).total_seconds() / 3600
        return 0 < hours_left <= NEAR_EXPIRATION_HOURS

    def __str__(self):
        return (f"{self.batch_id} | {self.product_type} | {self.supplier} | "
                f"{self.volume} gal | {self.temperature_f}F | "
                f"expires {self.expiration_date:%Y-%m-%d}")