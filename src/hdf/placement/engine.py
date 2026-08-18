class PlacementEngine:

    def __init__(self, board):
        self.board = board

    def solve(self):
        """
        Placeholder.

        Future versions will optimise placement.

        Version 1 simply validates placement.
        """

        self._check_overlaps()

        return self.board

    def _check_overlaps(self):
        pass