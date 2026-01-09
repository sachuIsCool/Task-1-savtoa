"""
Simple Smart Device Control System
Demonstrates Object-Oriented Programming concepts:
- Encapsulation: Private state management
- Inheritance: Device base class with specialized subclasses
- Polymorphism: Controller works with any device type
"""


class Device:
    """
    Base class for all smart devices.
    Encapsulates the device state and provides interface for control.
    """
    
    def __init__(self):
        """Initialize device with OFF state."""
        self.__state = False  # Private attribute: False = OFF, True = ON
    
    def turn_on(self):
        """
        Turn the device ON.
        This method should be overridden by subclasses to provide device-specific behavior.
        """
        self.__state = True
    
    def turn_off(self):
        """
        Turn the device OFF.
        This method should be overridden by subclasses to provide device-specific behavior.
        """
        self.__state = False
    
    def get_status(self):
        """
        Safely check the device status.
        Returns True if device is ON, False if OFF.
        """
        return self.__state
    
    def is_on(self):
        """
        Alternative method to check if device is ON.
        Returns True if device is ON, False if OFF.
        """
        return self.__state


class Motor(Device):
    """
    Motor device that inherits from Device.
    Provides motor-specific behavior when turned on/off.
    """
    
    def turn_on(self):
        """Turn motor ON and print start message."""
        super().turn_on()  # Call parent method to update state
        print("Motor has started")
    
    def turn_off(self):
        """Turn motor OFF and print stop message."""
        super().turn_off()  # Call parent method to update state
        print("Motor has stopped")


class Light(Device):
    """
    Light device that inherits from Device.
    Provides light-specific behavior when turned on/off.
    """
    
    def turn_on(self):
        """Turn light ON and print switch on message."""
        super().turn_on()  # Call parent method to update state
        print("Light switched on")
    
    def turn_off(self):
        """Turn light OFF and print switch off message."""
        super().turn_off()  # Call parent method to update state
        print("Light switched off")


class Controller:
    """
    Controller class that works with any device type.
    Demonstrates polymorphism - works with any Device subclass.
    """
    
    def __init__(self, device):
        """
        Initialize controller with a device.
        
        Args:
            device: Any object that inherits from Device class
        """
        self.device = device
    
    def operate_device(self):
        """
        Operate the device: turn it ON, then turn it OFF.
        This method works with any device type through polymorphism.
        """
        self.device.turn_on()
        self.device.turn_off()


# Driver code / Testing
if __name__ == "__main__":
    # Create device objects
    motor = Motor()
    light = Light()
    
    # Create controllers for each device
    motor_controller = Controller(motor)
    light_controller = Controller(light)
    
    # Run both controllers
    motor_controller.operate_device()
    light_controller.operate_device()

