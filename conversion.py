value = input("Enter a number: ")
print("Original value: ", value, "type:", type(value))

int_value = int(value)
print("After int() conversion:", int_value, "type:", type(int_value))

float_value = float(value)
print("After float() conversion:", float_value, "type:", type(float_value))

str_value = str(int_value)
print("After str() conversion:", str_value, "type:", type(str_value))

bool_value = bool(int_value)
print("After bool() conversion:", bool_value, "type:", type(bool_value))