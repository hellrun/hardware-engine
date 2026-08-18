from hdf.routing import Path


def manhattan(
    *,
    net,
    start,
    end,
    width,
    layer="F.Cu",
    prefer="horizontal",
):
    if prefer == "horizontal":
        corner = start.__class__(
            end.x,
            start.y,
        )
    else:
        corner = start.__class__(
            start.x,
            end.y,
        )

    return Path(
        net=net,
        points=(
            start,
            corner,
            end,
        ),
        width=width,
        layer=layer,
    )