import drawsvg as draw

from lib import LINES, NORMAL_LINE, WIDTH, lerp, point, register


@register("An example")
def example0() -> draw.Drawing:
    param = 0.3
    height = WIDTH * 0.25
    img = draw.Drawing(WIDTH, height)
    points = [(WIDTH * 0.15, height * 0.92), (WIDTH * 0.85, height * 0.08)]
    point_2 = lerp(points[0], points[1], param)
    img.append(draw.Line(*points[0], *points[1], **LINES[1]))
    img.append(draw.Line(*points[0], *point_2, **NORMAL_LINE))
    img.append(point(*points[0], fill=False))
    img.append(point(*points[1], fill=False))
    img.append(point(*point_2))
    return img


@register("An example with math $s =0.3$")
def example1() -> draw.Drawing:
    param = 0.3
    height = WIDTH * 0.25
    img = draw.Drawing(WIDTH, height)
    points = [(WIDTH * 0.15, height * 0.92), (WIDTH * 0.85, height * 0.08)]
    point_2 = lerp(points[0], points[1], param)
    img.append(draw.Line(*points[0], *points[1], **LINES[1]))
    img.append(draw.Line(*points[0], *point_2, **NORMAL_LINE))
    img.append(point(*points[0], fill=False))
    img.append(point(*points[1], fill=False))
    img.append(point(*point_2))
    return img
