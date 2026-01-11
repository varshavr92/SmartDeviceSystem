from devices.motor import Motor
from devices.light import Light
from controller.controller import Controller

def main():
    motor = Motor()
    light = Light()

    motor_controller = Controller(motor)
    light_controller = Controller(light)

    
    light_controller.operate()
    motor_controller.operate()

if __name__ == "__main__":
    main()
