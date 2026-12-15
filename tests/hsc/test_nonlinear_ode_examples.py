import math
import unittest


class NonlinearODEExampleTests(unittest.TestCase):
    """Numerical sanity checks for closed-form educational examples only."""

    def assertClose(self, left, right, places=10):
        self.assertAlmostEqual(left, right, places=places)

    def test_logistic_equilibria_and_local_derivatives(self):
        field = lambda x: x * (1.0 - x)
        derivative = lambda x: 1.0 - 2.0 * x
        self.assertClose(field(0.0), 0.0)
        self.assertClose(field(1.0), 0.0)
        self.assertGreater(derivative(0.0), 0.0)
        self.assertLess(derivative(1.0), 0.0)

    def test_logistic_closed_form_satisfies_vector_field(self):
        c, t = 2.5, 0.7
        q = c * math.exp(-t)
        x = 1.0 / (1.0 + q)
        derivative = q / ((1.0 + q) ** 2)
        self.assertClose(derivative, x * (1.0 - x))

    def test_cubic_decay_solution_satisfies_vector_field(self):
        x0, t = 1.7, 0.8
        denominator = 1.0 + 2.0 * x0 * x0 * t
        x = x0 / math.sqrt(denominator)
        derivative = -(x0 ** 3) / (denominator ** 1.5)
        self.assertClose(derivative, -(x ** 3))

    def test_cubic_growth_solution_satisfies_vector_field_before_blowup(self):
        x0, t = 0.8, 0.4
        denominator = 1.0 - 2.0 * x0 * x0 * t
        self.assertGreater(denominator, 0.0)
        x = x0 / math.sqrt(denominator)
        derivative = (x0 ** 3) / (denominator ** 1.5)
        self.assertClose(derivative, x ** 3)

    def test_same_zero_jacobian_does_not_determine_nonlinear_stability(self):
        self.assertClose(0.0, 0.0)  # f(x)=0 has derivative zero at the origin.
        self.assertClose(-3.0 * 0.0 ** 2, 0.0)  # f(x)=-x^3.
        self.assertClose(3.0 * 0.0 ** 2, 0.0)  # f(x)=x^3.

    def test_rotation_conserves_quadratic_lyapunov_candidate(self):
        x, y = 1.25, -0.75
        x_dot, y_dot = -y, x
        derivative = 2.0 * x * x_dot + 2.0 * y * y_dot
        self.assertClose(derivative, 0.0)

    def test_finite_time_blowup_solution_satisfies_vector_field(self):
        x0, t = 1.2, 0.3
        x = x0 / (1.0 - x0 * t)
        derivative = (x0 ** 2) / ((1.0 - x0 * t) ** 2)
        self.assertClose(derivative, x ** 2)


if __name__ == "__main__":
    unittest.main()
