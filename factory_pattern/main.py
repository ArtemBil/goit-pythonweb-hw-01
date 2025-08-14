from __future__ import annotations
from eu_vehicle_factory import EuVehicleFactory
from us_vehicle_factory import UsVehicleFactory

import logging

def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

    eu_vehicle_factory = EuVehicleFactory()
    us_vehicle_factory = UsVehicleFactory()

    # Використання
    vehicle1 = eu_vehicle_factory.create_car('Alfa', 'Romeo')
    vehicle2 = us_vehicle_factory.create_car('Toyota', 'Corolla')
    vehicle1.start_engine()
    vehicle2.start_engine()

    vehicle3 = eu_vehicle_factory.create_car("Kawasaki", "Ninja")
    vehicle4 = us_vehicle_factory.create_car("Harley-Davidson", "Sportster")
    vehicle3.start_engine()
    vehicle4.start_engine()

if __name__ == "__main__":
    main()
