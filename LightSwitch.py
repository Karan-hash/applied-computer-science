class LightSwitch():
    def __init__(self):
        self.switchIsOn = False
    
    def turnOn(self):
        self.switchIsOn = True
    
    def turnOff(self):
        self.switchIsOn = False
    
    def show(self):
        print(self.switchIsOn)

LightSwitchObject = LightSwitch()

# Calls to methods
LightSwitchObject.show()
LightSwitchObject.turnOn()
LightSwitchObject.show()
LightSwitchObject.turnOff()
LightSwitchObject.show()
LightSwitchObject.turnOn()
LightSwitchObject.show()


# Creating Multiple Instances from the Same Class

oLightSwitch1 = LightSwitch() # create a LightSwitch object
oLightSwitch2 = LightSwitch() # create another LightSwitch object
# Test code
oLightSwitch1.show()
oLightSwitch2.show()
oLightSwitch1.turnOn() # Turn switch 1 on
# Switch 2 should be off at start, but this makes it clearer
oLightSwitch2.turnOff()
oLightSwitch1.show()
oLightSwitch2.show()

'''
The instantiating process consists of five steps:
1. Our code asks Python to create an object from the LightSwitch class.
2. Python allocates space in memory for a LightSwitch object, then calls the
__init__() method of the LightSwitch class, passing in the newly created
object.
3. The __init__() method of the LightSwitch class runs. The new object
is assigned to the parameter self. The code of __init__() initializes
any instance variables in the object (in this case, the instance variable
self.switchIsOn).
4. Python returns the new object to the original caller.
5. The result of the original call is assigned into the variable LightSwitchObject, so
it now represents the object.
'''