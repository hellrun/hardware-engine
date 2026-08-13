from __future__ import annotations

from dataclasses import dataclass
from math import hypot

from hdf.constraints import (
    KeepClose,
    KeepShort,
)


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
    def check(
        self,
        board,
    ) -> ConstraintReport:
        results = []

        for constraint in board.constraints:
            if isinstance(
                constraint,
                KeepClose,
            ):
                result = self._check_keep_close(
                    board,
                    constraint,
                )

            elif isinstance(
                constraint,
                KeepShort,
            ):
                result = self._check_keep_short(
                    board,
                    constraint,
                )

            else:
                result = ConstraintResult(
                    passed=None,
                    constraint=constraint,
                    message=(
                        "Unsupported constraint type: "
                        f"{type(constraint).__name__}"
                    ),
                )

            results.append(
                result
            )

        return ConstraintReport(
            results=tuple(results)
        )

    def _component_by_ref(
        self,
        board,
        ref,
    ):
        for component in board.components:
            if component.ref == ref:
                return component

        raise ValueError(
            f"Unknown component reference: {ref}"
        )

    def _target_position(
        self,
        board,
        target: str,
    ):
        if ":" not in target:
            component = self._component_by_ref(
                board,
                target,
            )

            return component.position

        component_ref, endpoint = target.split(
            ":",
            1,
        )

        component = self._component_by_ref(
            board,
            component_ref,
        )

        if endpoint in component.pads:
            return component.pad_position(
                endpoint
            )

        return component.pin_position(
            endpoint
        )

    def _check_keep_close(
        self,
        board,
        constraint: KeepClose,
    ) -> ConstraintResult:
        component = self._component_by_ref(
            board,
            constraint.component,
        )

        source_position = component.position

        try:
            target_position = self._target_position(
                board,
                constraint.target,
            )

        except ValueError as exc:
            return ConstraintResult(
                passed=False,
                constraint=constraint,
                message=str(exc),
            )

        distance = hypot(
            source_position.x - target_position.x,
            source_position.y - target_position.y,
        )

        passed = (
            distance
            <= constraint.max_distance_mm
        )

        relation = "<=" if passed else ">"

        return ConstraintResult(
            passed=passed,
            constraint=constraint,
            message=(
                f"{constraint.component} -> "
                f"{constraint.target}: "
                f"{distance:.2f} mm "
                f"{relation} "
                f"{constraint.max_distance_mm:.2f} mm"
            ),
        )

    def _check_keep_short(
        self,
        board,
        constraint: KeepShort,
    ) -> ConstraintResult:
        matching_tracks = [
            track
            for track in board.tracks
            if track.net == constraint.net
        ]

        if not matching_tracks:
            return ConstraintResult(
                passed=None,
                constraint=constraint,
                message=(
                    f"{constraint.net}: route-length checking "
                    "deferred until routing exists"
                ),
            )

        length = sum(
            track.length
            for track in matching_tracks
        )

        if constraint.max_length_mm is None:
            return ConstraintResult(
                passed=True,
                constraint=constraint,
                message=(
                    f"{constraint.net}: "
                    f"{length:.2f} mm routed"
                ),
            )

        passed = (
            length
            <= constraint.max_length_mm
        )

        relation = "<=" if passed else ">"

        return ConstraintResult(
            passed=passed,
            constraint=constraint,
            message=(
                f"{constraint.net}: "
                f"{length:.2f} mm "
                f"{relation} "
                f"{constraint.max_length_mm:.2f} mm"
            ),
        )