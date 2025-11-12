# as per lab 7

from machine import Pin, PWM 
servo = PWM(Pin(0), freq=50) 

def get_values(angle: float) -> int: 
    pulse_width = 500 + (2500 - 500) * angle / 180 
    duty_cycle = pulse_width / 20000 
    get_angle_value = duty_cycle * 65535 
    return int(get_angle_value) 

print(get_values(181))

def translate(angle: float) -> int:

	MIN = get_values(0) # 0 degrees
	MAX = get_values(180) # 180 degrees
	DIFF = (MAX - MIN) / 180 # value per degree

	# clamp angle to be between 0 and 180
	angle = max(0, min(180, angle))

	return int(angle * DIFF + MIN)


print(translate(180))