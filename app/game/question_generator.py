import random


class QuestionGenerator:
    """
    Generates arithmetic questions based on
    the selected operation and difficulty level.
    """

    def __init__(self, operation, level):
        self.operation = operation
        self.level = level

    def generate(self):

        operation = self.operation

        if operation == "addition":
            return self.generate_addition()

        elif operation == "subtraction":
            return self.generate_subtraction()

        elif operation == "multiplication":
            return self.generate_multiplication()

        elif operation == "division":
            return self.generate_division()

        elif operation == "mixed":
            return self.generate_mixed()

        else:
            return self.generate_addition()


    # GET NUMBERS BASED ON LEVEL

    def get_numbers(self):

        if self.level == "easy":

            a = random.randint(1, 9)
            b = random.randint(1, 9)

        elif self.level == "normal":

            a = random.randint(1, 99)
            b = random.randint(1, 99)

        elif self.level == "intermediate":

            a = random.choice(
                range(10, 100, 10)
            )

            b = random.choice(
                range(10, 100, 10)
            )

        elif self.level == "advanced":

            a = random.choice(
                range(100, 1000, 100)
            )

            b = random.choice(
                range(100, 1000, 100)
            )

        else:

            a = random.randint(1, 9)
            b = random.randint(1, 9)

        return a, b


    # ADDITION

    def generate_addition(self):

        a, b = self.get_numbers()

        answer = a + b

        return {
            "question": f"{a} + {b}",
            "answer": answer
        }


    # SUBTRACTION

    def generate_subtraction(self):

        a, b = self.get_numbers()

        # Avoid negative answers

        if b > a:
            a, b = b, a

        answer = a - b

        return {
            "question": f"{a} − {b}",
            "answer": answer
        }


    # MULTIPLICATION

    def generate_multiplication(self):

        a, b = self.get_numbers()

        answer = a * b

        return {
            "question": f"{a} × {b}",
            "answer": answer
        }


    # DIVISION

    def generate_division(self):

        # Generate divisor and quotient
        # so the answer is always a whole number.

        if self.level == "easy":

            divisor = random.randint(1, 9)
            quotient = random.randint(1, 9)

        elif self.level == "normal":

            divisor = random.randint(1, 9)
            quotient = random.randint(1, 20)

        elif self.level == "intermediate":

            divisor = random.choice(
                range(10, 100, 10)
            )

            quotient = random.randint(1, 9)

        elif self.level == "advanced":

            divisor = random.choice(
                range(100, 1000, 100)
            )

            quotient = random.randint(1, 9)

        else:

            divisor = random.randint(1, 9)
            quotient = random.randint(1, 9)

        dividend = divisor * quotient

        return {
            "question": f"{dividend} ÷ {divisor}",
            "answer": quotient
        }


    # MIXED

    def generate_mixed(self):

        operations = [
            "addition",
            "subtraction",
            "multiplication",
            "division"
        ]

        selected_operation = random.choice(
            operations
        )

        generator = QuestionGenerator(
            selected_operation,
            self.level
        )

        return generator.generate()