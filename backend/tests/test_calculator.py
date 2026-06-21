from app.tools.calculator import CalculatorTool


def test_calculator_evaluates_safe_arithmetic():
    assert CalculatorTool().run("2 + 3 * 4") == "14"


def test_calculator_rejects_non_numeric_code():
    result = CalculatorTool().run("__import__('os').system('echo bad')")
    assert result.startswith("Calculator error")
