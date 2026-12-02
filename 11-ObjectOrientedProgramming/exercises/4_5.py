# A main program that creates a thermometer, measures the temperature and displays it.

from thermometer import Thermometer

def main():
    # object creation
    thermo = Thermometer()

    # object usage
    thermo.turn_on()
    thermo.measure()
    thermo.display()
    thermo.turn_off()

if __name__ == "__main__":
    main()
