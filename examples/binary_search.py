"""A better program, to show a check ranking two: halve what is left each time."""


def guess(request):
    return (request["low"] + request["high"]) // 2
