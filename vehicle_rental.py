class Vehicle:
    total_vehicles = 0
    def __init__(self, vehicle_id, brand, model, rental_price_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rental_price_per_day = float(rental_price_per_day)
        self.is_rented = False
        Vehicle.total_vehicles += 1
    
    def rent(self):
        """Function to marke rented vehicles"""
        if self.is_rented:
            print('Vehicle is rented')
            return False
        self.is_rented = True
        return True
    
    def return_vehicle(self):
        """Function to return rented vehicle and then make it available"""
        self.is_rented = False

    def _price_multiplier(self):
        return 1.0

    def calculate_rental_cost(self, days):
        """Function to calculate total cost"""
        return round(self.rental_price_per_day * self._price_multiplier() * days, 2)
    
    def get_details(self):
        """Function to return vehicle information"""
        status = "Rented" if self.is_rented else "Available"
        print('--------------------------Vehicle information--------------------------')
        print(f'Vehicle id ---> {self.vehicle_id}')
        print(f'Vehicle brand --->  {self.brand}')
        print(f'Vehicle model --->  {self.model}')
        print(f'Rental price per day ---> {self.rental_price_per_day}')
        print(f'Status ---> {status}')

class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, num_doors):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors

    def _price_multiplier(self):
        return 1.0
    
    def get_details(self):
        super().get_details()
        print(f"Number of doors ---> {self.num_doors}")
        print('-----------------------------------------------------------------------')

class Motorcycle(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, engine_cc):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.engine_cc = engine_cc

    def _price_multiplier(self):
        return 0.7
    
    def get_details(self):
        super().get_details()
        print(f"Engine CC ---> {self.engine_cc}")
        print('-----------------------------------------------------------------------')

class Truck(Vehicle):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, cargo_capacity_tons):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.cargo_capacity_tons = float(cargo_capacity_tons)

    def _price_multiplier(self):
        return 1.5
    
    def get_details(self):
        super().get_details()
        print(f"Cargo capacity tons ---> {self.cargo_capacity_tons}")
        print('-----------------------------------------------------------------------')

if __name__ == "__main__":
    car = Car("V001", "Toyota", "Camry", 50, 4)
    motorcycle = Motorcycle("V002", "Harley", "Street 750", 40, 750)
    truck = Truck("V003", "Ford", "F-150", 80, 2.5)

    car.rent()
    print(car.is_rented)
    cost = car.calculate_rental_cost(5)
    print(f"Rental cost for 5 days: ${cost}")
    print(motorcycle.get_details())
    car.rent()
    car.return_vehicle()
    print(car.is_rented)
    print(f"Total vehicles: {Vehicle.total_vehicles}")