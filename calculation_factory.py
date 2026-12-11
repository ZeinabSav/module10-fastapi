class Add:
    def calculate(self, a, b):
        return a + b


class Sub:
    def calculate(self, a, b):
        return a - b


class Multiply:
    def calculate(self, a, b):
        return a * b


class Divide:
    def calculate(self, a, b):
        if b == 0:
            raise ValueError("Division by zero")
        return a / b


# NEW
class Power:
    def calculate(self, a, b):
        return a ** b


# NEW
class Modulus:
    def calculate(self, a, b):
        if b == 0:
            raise ValueError("Modulus by zero")
        return a % b


class CalculationFactory:

    @staticmethod
    def get_operation(operation_type):

        operations = {
            "Add": Add(),
            "Sub": Sub(),
            "Multiply": Multiply(),
            "Divide": Divide(),
            "Power": Power(),      # NEW
            "Modulus": Modulus()   # NEW
        }

        return operations[operation_type]