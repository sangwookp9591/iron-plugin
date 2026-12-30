extends RefCounted
const C = preload("res://params.gd")
const SPEED = C.SPEED
const COUNT = C.COUNT
const WIDTH = C.WIDTH
var x := 0.0
var distance := 0.0
var passed := 0
var score := 0
func center(i: int) -> float:
    return 3.0 if i % 2 == 0 else -3.0
func step(axis: float, dt: float):
    if passed >= COUNT:
        return
    x = clampf(x + axis * 10.0 * dt, -8.0, 8.0)
    distance += SPEED * dt
    if distance >= (passed+1)*24:
        if absf(x-center(passed)) <= WIDTH*0.5:
            score += 1
        passed += 1
