from __future__ import annotations

from dataclasses import dataclass
from math import hypot

from hdf.constraints import KeepClose, KeepShort


@dataclass(frozen=True)
class ConstraintResult:
    passed: bool | None
    constraint: object
    message: str

    @property
    def status(self) -> str:
        if self.passed is True:
            return "PASS"

        if self.passed is False:
            return "FAIL"

        return "DEFERRED"


@dataclass(frozen=True)
class ConstraintReport:
    results: tuple[ConstraintResult, ...]

    @property
    def passed(self) -> int:
        return sum(
            result.passed is True
            for result in self.results
        )

    @property
    def failed(self) -> int:
        return sum(
            result.passed is False
            for result in self.results
        )

    @property
    def deferred(self) -> int:
        return sum(
            result.passed is None
            for result in self.results
        )

    @property
    def ok(self) -> bool:
        return self.failed == 0


class ConstraintChecker:
    def check(self, board) -> ConstraintReport:
        results = []

        for constraint in board.constraints:
            if isinstance(constraint, KeepClose):
                result = self._check_keep_close(
                    board,
                    constraint,
                )

            elif isinstance(constraint, KeepShort):
                result = self._check_keep_short(
                    board,
                    constraint,
                )

            else:
                result = ConstraintResult(
                    passed=None,
                    constraint=constraint,
                    message=(
                        f"Unsupported constraint type: "
                        f"{type(constraint).__name__}"
                    ),
                )

            results.append(result)

        return ConstraintReport(
            results=tuple(results)
        )

    def _component_by_ref(self, board, ref):
        for component in board.components:
            if component.ref == ref:
                return component

        raise ValueError(
            f"Unknown component reference: {ref}"
        )

    def _target_component_ref(self, target: str) -> str:
        # Targets currently look like:
        #
        # U1:-IN
        # U1:+VS
        #
        # For v1 of the checker we measure against the component
        # placement origin. Exact pin geometry will be introduced
        # later.

        return target.split(":", 1)[0]

    def _check_keep_close(
        self,
        board,
        constraint: KeepClose,
    ) -> ConstraintResult:

        component = self._component_by_ref(
            board,
            constraint.component,
        )

        target_ref = self._target_component_ref(
            constraint.target
        )

        target = self._component_by_ref(
            board,
            target_ref,
        )

        dx = (
            component.position.x
            - target.position.x
        )

        dy = (
            component.position.y
            - target.position.y
        )

        distance = hypot(dx, dy)

        passed = (
            distance
            <= constraint.max_distance_mm
        )

        relation = (
            "<="
            if passed
            else ">"
        )

        message = (
            f"{constraint.component} -> "
            f"{constraint.target}: "
            f"{distance:.2f} mm "
            f"{relation} "
            f"{constraint.max_distance_mm:.2f} mm"
        )

        return ConstraintResult(
            passed=passed,
            constraint=constraint,
            message=message,
        )

    def _check_keep_short(
        self,
        board,
        constraint: KeepShort,
    ) -> ConstraintResult:

        # We deliberately do not estimate routed length from a
        # ratsnest. KeepShort should ultimately measure actual
        # generated copper, not straight-line guesses.

        return ConstraintResult(
            passed=None,
            constraint=constraint,
            message=(
                f"{constraint.net}: route-length checking "
                f"deferred until routing exists"
            ),
        )