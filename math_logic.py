class CalculatorEngine:
    def evaluate(self, expression: str):
        try:
            # Biztonságosabb eval (csak alap műveletek)
            allowed_chars = "0123456789+-*/.()"
            if any(char not in allowed_chars for char in expression):
                raise ValueError("Érvénytelen karakter!")

            result = eval(expression)
            return result
        except Exception:
            raise ValueError("Hibás kifejezés!")