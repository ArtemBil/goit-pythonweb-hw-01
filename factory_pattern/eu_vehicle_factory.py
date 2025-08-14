from vehicle_factory import VehicleFactory
from car import Car
from motorcycle import Motorcycle

class EuVehicleFactory(VehicleFactory):
    REGION = 'EU Spec'

    def create_car(self, make, model):
        return Car(make, f"{model} {self.REGION}")

    def create_motorcycle(self, make, model):
        return Motorcycle(make, f"{model} {self.REGION}")