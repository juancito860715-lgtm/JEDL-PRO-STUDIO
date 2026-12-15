"""Exact-rational analysis of equilibria in finite-dimensional affine systems.

This module is descriptive mathematics only. It does not fit or select a model,
nor apply a dynamical system to semantic or historical data.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Literal, Sequence

RationalInput = int | Fraction
EquilibriumStatus = Literal["unique", "infinite", "none"]


@dataclass(frozen=True)
class EquilibriumAnalysis:
    status: EquilibriumStatus
    rank: int
    nullity: int
    particular_solution: tuple[Fraction, ...] | None
    nullspace_basis: tuple[tuple[Fraction, ...], ...]


def _fraction(value: RationalInput) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError("Only int and fractions.Fraction values are accepted.")
    return Fraction(value)


def _validated_system(
    matrix: Sequence[Sequence[RationalInput]],
    vector: Sequence[RationalInput],
) -> tuple[list[list[Fraction]], list[Fraction]]:
    n = len(matrix)
    if n == 0:
        raise ValueError("The matrix must be non-empty.")
    if len(vector) != n:
        raise ValueError("The vector length must match the matrix dimension.")
    if any(len(row) != n for row in matrix):
        raise ValueError("The matrix must be square.")
    a = [[_fraction(value) for value in row] for row in matrix]
    b = [_fraction(value) for value in vector]
    return a, b


def analyze_affine_equilibria(
    matrix: Sequence[Sequence[RationalInput]],
    offset: Sequence[RationalInput],
) -> EquilibriumAnalysis:
    """Classify equilibria of x' = A x + b by solving A x = -b exactly.

    A particular solution plus arbitrary linear combinations of the nullspace
    basis describes the full equilibrium set when it is non-empty.
    """
    a, b = _validated_system(matrix, offset)
    n = len(a)
    augmented = [row[:] + [-b[i]] for i, row in enumerate(a)]

    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(n):
        selected = next(
            (r for r in range(pivot_row, n) if augmented[r][column] != 0),
            None,
        )
        if selected is None:
            continue
        augmented[pivot_row], augmented[selected] = (
            augmented[selected],
            augmented[pivot_row],
        )
        pivot = augmented[pivot_row][column]
        augmented[pivot_row] = [value / pivot for value in augmented[pivot_row]]
        for r in range(n):
            if r == pivot_row:
                continue
            factor = augmented[r][column]
            if factor:
                augmented[r] = [
                    current - factor * pivot_value
                    for current, pivot_value in zip(
                        augmented[r], augmented[pivot_row]
                    )
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == n:
            break

    rank = len(pivot_columns)
    free_columns = [c for c in range(n) if c not in pivot_columns]
    basis: list[tuple[Fraction, ...]] = []
    for free_column in free_columns:
        vector = [Fraction(0) for _ in range(n)]
        vector[free_column] = Fraction(1)
        for r, pivot_column in enumerate(pivot_columns):
            vector[pivot_column] = -augmented[r][free_column]
        basis.append(tuple(vector))

    inconsistent = any(
        all(augmented[r][c] == 0 for c in range(n))
        and augmented[r][n] != 0
        for r in range(n)
    )
    if inconsistent:
        return EquilibriumAnalysis(
            status="none",
            rank=rank,
            nullity=n - rank,
            particular_solution=None,
            nullspace_basis=tuple(basis),
        )

    particular = [Fraction(0) for _ in range(n)]
    for r, column in enumerate(pivot_columns):
        particular[column] = augmented[r][n]

    status: EquilibriumStatus = "unique" if rank == n else "infinite"
    return EquilibriumAnalysis(
        status=status,
        rank=rank,
        nullity=n - rank,
        particular_solution=tuple(particular),
        nullspace_basis=tuple(basis),
    )


def trajectory_residual(
    matrix: Sequence[Sequence[RationalInput]],
    offset: Sequence[RationalInput],
    state: Sequence[RationalInput],
    derivative: Sequence[RationalInput],
) -> tuple[Fraction, ...]:
    """Return x_dot - (A x + b), zero iff the supplied jet satisfies the ODE."""
    a, b = _validated_system(matrix, offset)
    n = len(a)
    if len(state) != n or len(derivative) != n:
        raise ValueError("State and derivative dimensions must match the matrix.")
    x = [_fraction(value) for value in state]
    dx = [_fraction(value) for value in derivative]
    return tuple(
        dx[i] - sum(a[i][j] * x[j] for j in range(n)) - b[i]
        for i in range(n)
    )
