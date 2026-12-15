import unittest
from fractions import Fraction

from affine_linear_systems import (
    analyze_affine_equilibria,
    trajectory_residual,
)


class AffineEquilibriumTests(unittest.TestCase):
    def test_invertible_matrix_has_unique_equilibrium(self):
        result = analyze_affine_equilibria([[-1, 0], [0, -2]], [1, 2])
        self.assertEqual(result.status, "unique")
        self.assertEqual(result.rank, 2)
        self.assertEqual(result.nullity, 0)
        self.assertEqual(result.particular_solution, (Fraction(1), Fraction(1)))
        self.assertEqual(result.nullspace_basis, ())

    def test_singular_compatible_system_has_affine_equilibrium_set(self):
        result = analyze_affine_equilibria([[-1, 0], [0, 0]], [1, 0])
        self.assertEqual(result.status, "infinite")
        self.assertEqual(result.rank, 1)
        self.assertEqual(result.nullity, 1)
        self.assertEqual(result.particular_solution, (Fraction(1), Fraction(0)))
        self.assertEqual(result.nullspace_basis, ((Fraction(0), Fraction(1)),))

    def test_singular_incompatible_system_has_no_equilibrium(self):
        result = analyze_affine_equilibria([[-1, 0], [0, 0]], [1, 1])
        self.assertEqual(result.status, "none")
        self.assertIsNone(result.particular_solution)
        self.assertEqual(result.nullspace_basis, ((Fraction(0), Fraction(1)),))

    def test_exact_fraction_arithmetic(self):
        result = analyze_affine_equilibria([[2, 0], [0, 3]], [1, 1])
        self.assertEqual(
            result.particular_solution,
            (Fraction(-1, 2), Fraction(-1, 3)),
        )

    def test_moving_algebraic_root_is_not_automatically_a_solution(self):
        # x' = x - t. At t=3, x*=3 is the instantaneous algebraic root,
        # but x*'=1 while the vector field at x=3 is zero.
        moving_root_residual = trajectory_residual([[1]], [-3], [3], [1])
        self.assertEqual(moving_root_residual, (Fraction(1),))

        # P(t)=t+1 is an actual particular solution; at t=3, P=4 and P'=1.
        particular_residual = trajectory_residual([[1]], [-3], [4], [1])
        self.assertEqual(particular_residual, (Fraction(0),))

    def test_rejects_non_square_matrix_and_inexact_float(self):
        with self.assertRaises(ValueError):
            analyze_affine_equilibria([[1, 2]], [0])
        with self.assertRaises(TypeError):
            analyze_affine_equilibria([[1.0]], [0])

    def test_rejects_dimension_mismatch(self):
        with self.assertRaises(ValueError):
            analyze_affine_equilibria([[1, 0], [0, 1]], [1])
        with self.assertRaises(ValueError):
            trajectory_residual([[1]], [0], [1, 2], [0])


if __name__ == "__main__":
    unittest.main()
