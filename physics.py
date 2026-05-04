# physics.py — Drone physics
#
# This file handles how the drone moves.
# It is kept separate from the graphics so we can test it easily.

SPEED = 5.0  # movement speed in units per second


class DronePhysics:
    """
    Keeps track of where the drone is.

    Position:  x (left/right),  y (up/down),  z (forward/back)
    """

    def __init__(self):
        # Start the drone in the air so it doesn't immediately hit the ground
        self.x = 0.0
        self.y = 5.0
        self.z = 0.0

    def update(self, move_x, move_y, move_z, dt):
        """
        Update the drone every frame.

        move_x  — -1 (left), 0 (still), +1 (right)
        move_y  — -1 (down / Shift), 0 (hover), +1 (up / Space)
        move_z  — -1 (back),  0 (still), +1 (forward)
        dt      — seconds since the last frame (usually about 0.016)
        """

        self.x += move_x * SPEED * dt
        self.y += move_y * SPEED * dt
        self.z += move_z * SPEED * dt

        # Stop the drone going through the floor
        if self.y < 0.5:
            self.y = 0.5
