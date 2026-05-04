# tests/test_physics.py — Tests for the drone physics
#
# These tests check the physics math without needing a game window.
# Run them with:  pytest

from physics import DronePhysics


def simulate(physics, move_x, move_y, move_z, seconds):
    """Run the physics for a given number of seconds (at 60 fps)."""
    dt = 1 / 60
    for _ in range(int(seconds * 60)):
        physics.update(move_x, move_y, move_z, dt)


def test_drone_starts_in_the_air():
    """Drone should start above the ground."""
    p = DronePhysics()
    assert p.y > 0


def test_space_lifts_drone():
    """Pressing Space (move_y=1) should make the drone rise."""
    p = DronePhysics()
    start_y = p.y
    simulate(p, move_x=0, move_y=1, move_z=0, seconds=1)
    assert p.y > start_y


def test_shift_lowers_drone():
    """Pressing Shift (move_y=-1) should make the drone sink."""
    p = DronePhysics()
    start_y = p.y
    simulate(p, move_x=0, move_y=-1, move_z=0, seconds=0.5)
    assert p.y < start_y


def test_drone_hovers_without_input():
    """With no input the drone should stay at the same height."""
    p = DronePhysics()
    start_y = p.y
    simulate(p, move_x=0, move_y=0, move_z=0, seconds=2)
    assert p.y == start_y


def test_drone_does_not_fall_through_floor():
    """The drone should never go below y=0.5."""
    p = DronePhysics()
    simulate(p, move_x=0, move_y=-1, move_z=0, seconds=100)
    assert p.y >= 0.5


def test_drone_moves_forward():
    """move_z=1 should move the drone forward (increasing z)."""
    p = DronePhysics()
    simulate(p, move_x=0, move_y=0, move_z=1, seconds=1)
    assert p.z > 0


def test_drone_moves_sideways():
    """move_x=1 should move the drone to the right (increasing x)."""
    p = DronePhysics()
    simulate(p, move_x=1, move_y=0, move_z=0, seconds=1)
    assert p.x > 0


def test_drone_stops_when_key_released():
    """The drone should stop the moment no key is pressed."""
    p = DronePhysics()
    simulate(p, move_x=1, move_y=0, move_z=0, seconds=1)
    stopped_x = p.x
    simulate(p, move_x=0, move_y=0, move_z=0, seconds=1)
    assert p.x == stopped_x
