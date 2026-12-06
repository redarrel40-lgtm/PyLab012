## Nouns: solar-system, simulation, planets, sun, mass, size, gravity, period, center, coordinate, point, distance, position, velocity
## Verbs: want, create, add, should, be, is, move, show, located, have, know, get, set
## Adjectives: able, coordinate

import math

class UniversalGravity:
    G = 1.0
U = UniversalGravity

class Sun:
    def __init__(self, name, radius, mass, temp, x=0.0, y=0.0):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.x = x
        self.y = y
    def get_mass(self):
        return self.mass
    def get_x_pos(self):
        return self.x
    def get_y_pos(self):
        return self.y
    def __str__(self):
        return f"{self.name}: pos=({self.x:.2f}, {self.y:.2f}), mass={self.mass}"

class Planet:
    def __init__(self, name, radius, mass, distance, x, y, vel_x=0.0, vel_y=0.0, color="white"):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.distance = distance
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        if isinstance(vel_x, str):
            self.color = vel_x
            self.vel_x = 0.0
        else:
            self.vel_x = vel_x if vel_x is not None else 0.0
            self.color = color
        self.vel_y = vel_y if vel_y is not None else 0.0
    def get_mass(self):
        return self.mass
    def get_distance(self):
        return self.distance
    def get_x_pos(self):
        return self.x
    def get_y_pos(self):
        return self.y
    def get_x_vel(self):
        return self.vel_x
    def get_y_vel(self):
        return self.vel_y
    def set_x_vel(self, new_x_vel):
        self.vel_x = new_x_vel
    def set_y_vel(self, new_y_vel):
        self.vel_y = new_y_vel
    def move_to(self, new_x, new_y):
        self.x = new_x
        self.y = new_y
    def set_distance(self, new_distance):
        self.distance = new_distance
    def __str__(self):
        return (
            f"{self.name} ({self.color}): pos=({self.x:.2f}, {self.y:.2f}, "
        )

class SolarSystem:
    def __init__(self):
        self.the_sun = None
        self.planets = []
    def add_sun(self, the_sun):
        self.the_sun = the_sun
    def add_planet(self, new_planet):
        self.planets.append(new_planet)
    def show_planets(self):
        for planet in self.planets:
            print(planet)
    def move_planets(self):
        dt = 0.001
        for planet in self.planets:
            planet.move_to(
                planet.get_x_pos() + dt * planet.get_x_vel(),
                planet.get_y_pos() + dt * planet.get_y_vel(),
            )
            dist_x = self.the_sun.get_x_pos() - planet.get_x_pos()
            dist_y = self.the_sun.get_y_pos() - planet.get_y_pos()
            new_distance = math.sqrt(dist_x ** 2 + dist_y ** 2)
            planet.set_distance(new_distance)

            if new_distance > 0:
                acc_x = U.G * self.the_sun.get_mass() * dist_x / new_distance**3
                acc_y = U.G * self.the_sun.get_mass() * dist_y / new_distance**3
            else:
                acc_x = 0.0
                acc_y = 0.0
            planet.set_x_vel(planet.get_x_vel() + dt * acc_x)
            planet.set_y_vel(planet.get_y_vel() + dt * acc_y)

class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods
    def run(self):
        for period in range(1, self.num_periods + 1):
            self.solar_system.move_planets()
            if period % 250 == 0 or period == 1:
                print(f"--- Period {period} ---")
                self.solar_system.show_planets()

if __name__ == "__main__":
    solar_system = SolarSystem()

    the_sun = Sun("SOL", 5000, 10000000, 5800)
    solar_system.add_sun(the_sun)

    earth = Planet("EARTH", 47.5, 1, 25, 5.0, 200.0, "green")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, 0.1, 62, 10.0, 125.0, "red")
    solar_system.add_planet(mars)

    simulation = Simulation(solar_system, 500, 500, 2000)
    simulation.run()
