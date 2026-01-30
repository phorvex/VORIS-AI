"""
VORIS - Calculation Engine
Complex mathematical computations and analytical operations.
"""

import logging
import re
import time
from typing import Any, Dict, Optional, Tuple, Union
from datetime import datetime, timedelta
from decimal import Decimal, getcontext
import math

logger = logging.getLogger(__name__)

# Try to import scientific libraries
try:
    import sympy
    from sympy import symbols, sympify, simplify, solve, integrate, diff
    from sympy import cos, sin, tan, exp, log, sqrt, factorial, pi, E
    from sympy.parsing.sympy_parser import parse_expr
    SYMPY_AVAILABLE = True
except ImportError:
    SYMPY_AVAILABLE = False
    logger.warning("SymPy not available. Install with: pip install sympy")

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False
    logger.warning("NumPy not available. Install with: pip install numpy")

try:
    from scipy import stats, optimize
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False
    logger.warning("SciPy not available. Install with: pip install scipy")


class CalculationType:
    """Types of calculations supported."""
    ARITHMETIC = "arithmetic"
    ALGEBRA = "algebra"
    CALCULUS = "calculus"
    STATISTICS = "statistics"
    FINANCIAL = "financial"
    UNIT_CONVERSION = "unit_conversion"
    DATE_TIME = "date_time"
    SCIENTIFIC = "scientific"


class CalculationEngine:
    """
    Advanced calculation engine for complex mathematical operations.
    Supports symbolic math, numerical computation, and various domains.
    """
    
    def __init__(self, precision: int = 50):
        """
        Initialize calculation engine.
        
        Args:
            precision: Decimal precision for calculations
        """
        self.precision = precision
        getcontext().prec = precision
        
        # Calculation history
        self.history = []
        
        # Unit conversion factors
        self.unit_conversions = self._init_unit_conversions()
        
        # Constants
        self.constants = {
            'pi': math.pi,
            'e': math.e,
            'phi': (1 + math.sqrt(5)) / 2,  # Golden ratio
            'c': 299792458,  # Speed of light (m/s)
            'g': 9.80665,  # Gravitational acceleration (m/s²)
            'h': 6.62607015e-34,  # Planck constant (J⋅s)
        }
        
        logger.info(f"CalculationEngine initialized (precision: {precision})")
    
    def _init_unit_conversions(self) -> Dict[str, Dict[str, float]]:
        """Initialize unit conversion factors."""
        return {
            'length': {
                'meter': 1.0,
                'kilometer': 1000.0,
                'centimeter': 0.01,
                'millimeter': 0.001,
                'mile': 1609.34,
                'yard': 0.9144,
                'foot': 0.3048,
                'inch': 0.0254
            },
            'mass': {
                'kilogram': 1.0,
                'gram': 0.001,
                'milligram': 0.000001,
                'pound': 0.453592,
                'ounce': 0.0283495,
                'ton': 1000.0
            },
            'temperature': {
                # Special handling required
            },
            'time': {
                'second': 1.0,
                'minute': 60.0,
                'hour': 3600.0,
                'day': 86400.0,
                'week': 604800.0,
                'year': 31536000.0
            },
            'data': {
                'byte': 1.0,
                'kilobyte': 1024.0,
                'megabyte': 1048576.0,
                'gigabyte': 1073741824.0,
                'terabyte': 1099511627776.0
            }
        }
    
    def calculate(self, expression: str, calc_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Calculate an expression.
        
        Args:
            expression: Mathematical expression or calculation request
            calc_type: Type of calculation (auto-detected if None)
        
        Returns:
            Dictionary with result and metadata
        """
        start_time = time.time()
        
        logger.info(f"Calculating: {expression}")
        
        try:
            # Auto-detect calculation type if not specified
            if calc_type is None:
                calc_type = self._detect_calculation_type(expression)
            
            # Route to appropriate handler
            if calc_type == CalculationType.ARITHMETIC:
                result = self._calculate_arithmetic(expression)
            elif calc_type == CalculationType.ALGEBRA:
                result = self._calculate_algebra(expression)
            elif calc_type == CalculationType.CALCULUS:
                result = self._calculate_calculus(expression)
            elif calc_type == CalculationType.STATISTICS:
                result = self._calculate_statistics(expression)
            elif calc_type == CalculationType.FINANCIAL:
                result = self._calculate_financial(expression)
            elif calc_type == CalculationType.UNIT_CONVERSION:
                result = self._convert_units(expression)
            elif calc_type == CalculationType.DATE_TIME:
                result = self._calculate_datetime(expression)
            elif calc_type == CalculationType.SCIENTIFIC:
                result = self._calculate_scientific(expression)
            else:
                result = self._calculate_general(expression)
            
            execution_time = time.time() - start_time
            
            # Store in history
            calc_record = {
                'timestamp': datetime.now().isoformat(),
                'expression': expression,
                'type': calc_type,
                'result': result,
                'execution_time': execution_time
            }
            self.history.append(calc_record)
            
            logger.info(f"Calculation complete: {result} ({execution_time:.3f}s)")
            
            return {
                'success': True,
                'expression': expression,
                'result': result,
                'type': calc_type,
                'execution_time_ms': int(execution_time * 1000)
            }
        
        except Exception as e:
            logger.error(f"Calculation error: {e}")
            return {
                'success': False,
                'expression': expression,
                'error': str(e),
                'type': calc_type
            }
    
    def _detect_calculation_type(self, expression: str) -> str:
        """Detect the type of calculation from the expression."""
        expr_lower = expression.lower()
        
        # Check for keywords
        if any(word in expr_lower for word in ['integrate', 'differentiate', 'derivative', 'limit']):
            return CalculationType.CALCULUS
        elif any(word in expr_lower for word in ['solve', 'equation', 'x=', 'y=']):
            return CalculationType.ALGEBRA
        elif any(word in expr_lower for word in ['mean', 'average', 'median', 'std', 'variance']):
            return CalculationType.STATISTICS
        elif any(word in expr_lower for word in ['convert', 'to', 'in']):
            return CalculationType.UNIT_CONVERSION
        elif any(word in expr_lower for word in ['days', 'hours', 'ago', 'from now', 'until']):
            return CalculationType.DATE_TIME
        elif any(word in expr_lower for word in ['compound interest', 'loan', 'mortgage', 'roi']):
            return CalculationType.FINANCIAL
        elif any(word in expr_lower for word in ['sin', 'cos', 'tan', 'log', 'exp', 'sqrt']):
            return CalculationType.SCIENTIFIC
        
        # Default to arithmetic
        return CalculationType.ARITHMETIC
    
    def _calculate_arithmetic(self, expression: str) -> Union[str, float]:
        """Calculate basic arithmetic expression."""
        # Clean expression
        expr = self._clean_expression(expression)
        
        try:
            # Handle factorial
            if '!' in expr:
                return self._calculate_factorial(expr)
            
            # Handle percentage
            if '%' in expr:
                expr = expr.replace('%', '/100')
            
            # Use eval for basic arithmetic (safe after cleaning)
            result = eval(expr, {"__builtins__": {}}, {
                "abs": abs,
                "round": round,
                "min": min,
                "max": max,
                "sum": sum,
                "pow": pow
            })
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    return str(int(result))
                elif abs(result) > 1e10 or abs(result) < 1e-10:
                    return f"{result:.3e}"
                else:
                    return f"{result:.6f}".rstrip('0').rstrip('.')
            
            return str(result)
        
        except Exception as e:
            logger.error(f"Arithmetic error: {e}")
            raise ValueError(f"Invalid arithmetic expression: {expression}")
    
    def _calculate_factorial(self, expression: str) -> str:
        """Calculate factorial."""
        match = re.search(r'(\d+)!', expression)
        if match:
            n = int(match.group(1))
            result = math.factorial(n)
            
            if result > 1e100:
                # Return in scientific notation for very large numbers
                return f"{result:.3e}"
            else:
                return str(result)
        
        raise ValueError("Invalid factorial expression")
    
    def _calculate_algebra(self, expression: str) -> str:
        """Solve algebraic equations."""
        if not SYMPY_AVAILABLE:
            return "SymPy library required for algebraic calculations"
        
        try:
            # Parse equation
            if '=' in expression:
                # Equation solving
                left, right = expression.split('=')
                x = symbols('x')
                equation = sympify(left) - sympify(right)
                solutions = solve(equation, x)
                
                if len(solutions) == 0:
                    return "No solution found"
                elif len(solutions) == 1:
                    return f"x = {solutions[0]}"
                else:
                    return f"Solutions: x = {', '.join(str(s) for s in solutions)}"
            else:
                # Simplification
                result = simplify(expression)
                return str(result)
        
        except Exception as e:
            logger.error(f"Algebra error: {e}")
            raise ValueError(f"Invalid algebraic expression: {expression}")
    
    def _calculate_calculus(self, expression: str) -> str:
        """Perform calculus operations."""
        if not SYMPY_AVAILABLE:
            return "SymPy library required for calculus calculations"
        
        try:
            expr_lower = expression.lower()
            x = symbols('x')
            
            # Integration
            if 'integrate' in expr_lower:
                # Extract function and limits
                match = re.search(r'integrate\s+(.+?)\s+from\s+(\S+)\s+to\s+(\S+)', expr_lower)
                if match:
                    func_str, lower, upper = match.groups()
                    func = parse_expr(func_str)
                    result = integrate(func, (x, sympify(lower), sympify(upper)))
                else:
                    # Indefinite integral
                    match = re.search(r'integrate\s+(.+)', expr_lower)
                    if match:
                        func = parse_expr(match.group(1))
                        result = integrate(func, x)
                
                return str(result)
            
            # Differentiation
            elif 'differentiate' in expr_lower or 'derivative' in expr_lower:
                match = re.search(r'(?:differentiate|derivative)\s+(.+)', expr_lower)
                if match:
                    func = parse_expr(match.group(1))
                    result = diff(func, x)
                    return str(result)
            
            return "Invalid calculus expression"
        
        except Exception as e:
            logger.error(f"Calculus error: {e}")
            raise ValueError(f"Invalid calculus expression: {expression}")
    
    def _calculate_statistics(self, expression: str) -> str:
        """Calculate statistical measures."""
        # Extract numbers from expression
        numbers = [float(n) for n in re.findall(r'-?\d+\.?\d*', expression)]
        
        if not numbers:
            return "No numbers found in expression"
        
        expr_lower = expression.lower()
        
        if 'mean' in expr_lower or 'average' in expr_lower:
            result = sum(numbers) / len(numbers)
            return f"{result:.4f}"
        elif 'median' in expr_lower:
            sorted_nums = sorted(numbers)
            n = len(sorted_nums)
            if n % 2 == 0:
                result = (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
            else:
                result = sorted_nums[n//2]
            return f"{result:.4f}"
        elif 'std' in expr_lower or 'standard deviation' in expr_lower:
            if NUMPY_AVAILABLE:
                result = np.std(numbers)
                return f"{result:.4f}"
            else:
                mean = sum(numbers) / len(numbers)
                variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
                result = math.sqrt(variance)
                return f"{result:.4f}"
        elif 'variance' in expr_lower:
            mean = sum(numbers) / len(numbers)
            variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
            return f"{variance:.4f}"
        elif 'sum' in expr_lower:
            return str(sum(numbers))
        elif 'min' in expr_lower or 'minimum' in expr_lower:
            return str(min(numbers))
        elif 'max' in expr_lower or 'maximum' in expr_lower:
            return str(max(numbers))
        
        return "Unknown statistical operation"
    
    def _calculate_financial(self, expression: str) -> str:
        """Calculate financial metrics."""
        expr_lower = expression.lower()
        
        # Extract numbers
        numbers = [float(n) for n in re.findall(r'-?\d+\.?\d*', expression)]
        
        if 'compound interest' in expr_lower:
            if len(numbers) >= 3:
                principal, rate, time = numbers[:3]
                rate_decimal = rate / 100
                amount = principal * ((1 + rate_decimal) ** time)
                interest = amount - principal
                return f"Amount: ${amount:.2f}, Interest: ${interest:.2f}"
        
        elif 'simple interest' in expr_lower:
            if len(numbers) >= 3:
                principal, rate, time = numbers[:3]
                interest = (principal * rate * time) / 100
                return f"Interest: ${interest:.2f}"
        
        elif 'roi' in expr_lower or 'return on investment' in expr_lower:
            if len(numbers) >= 2:
                gain, cost = numbers[:2]
                roi = ((gain - cost) / cost) * 100
                return f"ROI: {roi:.2f}%"
        
        return "Invalid financial calculation"
    
    def _convert_units(self, expression: str) -> str:
        """Convert between units."""
        expr_lower = expression.lower()
        
        # Extract value and units
        match = re.search(r'(\d+\.?\d*)\s*(\w+)\s+to\s+(\w+)', expr_lower)
        if not match:
            match = re.search(r'(\d+\.?\d*)\s*(\w+)\s+in\s+(\w+)', expr_lower)
        
        if match:
            value, from_unit, to_unit = match.groups()
            value = float(value)
            
            # Find unit category
            for category, units in self.unit_conversions.items():
                if from_unit in units and to_unit in units:
                    # Convert to base unit, then to target unit
                    base_value = value * units[from_unit]
                    result = base_value / units[to_unit]
                    return f"{result:.6f} {to_unit}".rstrip('0').rstrip('.')
            
            # Temperature conversion (special case)
            if from_unit in ['celsius', 'fahrenheit', 'kelvin']:
                result = self._convert_temperature(value, from_unit, to_unit)
                return f"{result:.2f} {to_unit}"
        
        return "Invalid unit conversion"
    
    def _convert_temperature(self, value: float, from_unit: str, to_unit: str) -> float:
        """Convert temperature between units."""
        # Convert to Celsius first
        if from_unit == 'fahrenheit':
            celsius = (value - 32) * 5/9
        elif from_unit == 'kelvin':
            celsius = value - 273.15
        else:
            celsius = value
        
        # Convert from Celsius to target
        if to_unit == 'fahrenheit':
            return celsius * 9/5 + 32
        elif to_unit == 'kelvin':
            return celsius + 273.15
        else:
            return celsius
    
    def _calculate_datetime(self, expression: str) -> str:
        """Calculate date and time operations."""
        expr_lower = expression.lower()
        now = datetime.now()
        
        # Extract numbers
        numbers = [int(n) for n in re.findall(r'\d+', expression)]
        
        if 'days ago' in expr_lower and numbers:
            target_date = now - timedelta(days=numbers[0])
            return target_date.strftime("%A, %B %d, %Y")
        
        elif 'days from now' in expr_lower and numbers:
            target_date = now + timedelta(days=numbers[0])
            return target_date.strftime("%A, %B %d, %Y")
        
        elif 'hours ago' in expr_lower and numbers:
            target_time = now - timedelta(hours=numbers[0])
            return target_time.strftime("%I:%M %p on %B %d, %Y")
        
        elif 'until' in expr_lower:
            # Calculate days until a date
            # Simplified version - would need date parsing for full implementation
            return "Date calculation feature"
        
        return "Invalid date/time calculation"
    
    def _calculate_scientific(self, expression: str) -> str:
        """Calculate scientific/trigonometric expressions."""
        expr = self._clean_expression(expression)
        
        try:
            # Safe scientific functions
            safe_dict = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "asin": math.asin,
                "acos": math.acos,
                "atan": math.atan,
                "sinh": math.sinh,
                "cosh": math.cosh,
                "tanh": math.tanh,
                "log": math.log,
                "log10": math.log10,
                "ln": math.log,
                "exp": math.exp,
                "sqrt": math.sqrt,
                "pow": pow,
                "abs": abs,
                "pi": math.pi,
                "e": math.e
            }
            
            result = eval(expr, {"__builtins__": {}}, safe_dict)
            
            if isinstance(result, float):
                if abs(result) < 1e-10:
                    return "0"
                elif abs(result) > 1e10:
                    return f"{result:.3e}"
                else:
                    return f"{result:.8f}".rstrip('0').rstrip('.')
            
            return str(result)
        
        except Exception as e:
            logger.error(f"Scientific calculation error: {e}")
            raise ValueError(f"Invalid scientific expression: {expression}")
    
    def _calculate_general(self, expression: str) -> str:
        """General calculation fallback."""
        try:
            return self._calculate_arithmetic(expression)
        except:
            if SYMPY_AVAILABLE:
                try:
                    result = sympify(expression)
                    return str(result)
                except:
                    pass
        
        raise ValueError("Could not parse expression")
    
    def _clean_expression(self, expression: str) -> str:
        """Clean and normalize expression."""
        # Remove words
        expr = re.sub(r'\b(?:calculate|compute|what|is|the|of)\b', '', expression, flags=re.IGNORECASE)
        
        # Normalize operators
        expr = expr.replace('×', '*').replace('÷', '/').replace('^', '**')
        
        # Remove extra whitespace
        expr = ' '.join(expr.split())
        
        return expr.strip()
    
    def get_history(self, limit: int = 10) -> list:
        """Get calculation history."""
        return self.history[-limit:]
    
    def clear_history(self):
        """Clear calculation history."""
        self.history = []
        logger.info("Calculation history cleared")


if __name__ == '__main__':
    # Test the calculation engine
    logging.basicConfig(level=logging.INFO)
    
    calc = CalculationEngine()
    
    test_expressions = [
        "2 + 2",
        "100!",
        "sin(pi/2)",
        "sqrt(144)",
        "integrate x^2 from 0 to 10",
        "mean of 1, 2, 3, 4, 5",
        "100 kilometers to miles",
        "compound interest 1000 at 5% for 10 years",
        "solve x^2 - 4 = 0"
    ]
    
    print("=== Calculation Engine Test ===\n")
    
    for expr in test_expressions:
        print(f"Expression: {expr}")
        result = calc.calculate(expr)
        if result['success']:
            print(f"Result: {result['result']}")
            print(f"Type: {result['type']}")
            print(f"Time: {result['execution_time_ms']}ms")
        else:
            print(f"Error: {result['error']}")
        print()
