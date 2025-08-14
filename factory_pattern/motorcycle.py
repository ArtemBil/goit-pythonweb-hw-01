from vehicle import Vehicle

import logging

logger = logging.getLogger(__name__)

class Motorcycle(Vehicle):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start_engine(self):
        logger.info(f"{self.make} {self.model}: Мотор заведено")
