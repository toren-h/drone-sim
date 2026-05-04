# main.py — Drone Simulator
#
# Run this file to play!  python main.py
#
# Controls:
#   W / S     — forward / backward
#   A / D     — left / right
#   SPACE     — fly up
#   SHIFT     — fly down
#   ESC       — quit

from ursina import Ursina, Entity, Sky, color, Vec3, held_keys, camera, Text, time

from physics import DronePhysics

# --- Create the app window ---
app = Ursina(title="Drone Simulator", borderless=False)


def add_outline(entity, thickness=3):
    """Add black edge lines visible from any angle using wireframe rendering."""
    outline = Entity(model="cube", parent=entity, scale=1.001, color=color.black)
    outline.setRenderModeWireframe(thickness)


# --- World ---
# A big green ground plane
Entity(model="plane", scale=100, color=color.green)

# Three colourful obstacles to fly around
red_box    = Entity(model="cube", position=Vec3( 5, 2,  5), scale=Vec3(2, 4, 2), color=color.red)
orange_box = Entity(model="cube", position=Vec3(-6, 2, 10), scale=Vec3(2, 4, 2), color=color.orange)
cyan_box   = Entity(model="cube", position=Vec3(10, 2, -4), scale=Vec3(2, 4, 2), color=color.cyan)

add_outline(red_box)
add_outline(orange_box)
add_outline(cyan_box)

Sky()  # blue sky background

# --- Drone ---
drone = Entity(model="cube", color=color.dark_gray, scale=0.5, position=Vec3(0, 5, 0))
add_outline(drone, thickness=4)

# --- Physics ---
physics = DronePhysics()

# --- Solid obstacle collision data ---
# Each entry is (centre, half-extents) matching the entity's position and scale/2
SOLID_OBSTACLES = [
    (Vec3( 5, 2,  5), Vec3(1, 2, 1)),   # red box
    (Vec3(-6, 2, 10), Vec3(1, 2, 1)),   # orange box
]
DRONE_HALF = 0.25  # drone scale is 0.5, so half-extent is 0.25

def is_colliding(pos):
    """Return True if the drone's bounding box overlaps any solid obstacle."""
    for centre, half in SOLID_OBSTACLES:
        if (abs(pos.x - centre.x) < DRONE_HALF + half.x and
            abs(pos.y - centre.y) < DRONE_HALF + half.y and
            abs(pos.z - centre.z) < DRONE_HALF + half.z):
            return True
    return False


# --- Controls hint ---
Text(
    "SPACE: up   SHIFT: down   WASD: move   ESC: quit",
    position=(0, -0.45),
    origin=(0, 0),
    color=color.white,
)

# --- update() is called automatically every frame by Ursina ---
def update():
    dt = time.dt  # time since last frame in seconds

    # Read keyboard input — the drone only moves while a key is held
    move_y = 1 if held_keys["space"] else -1 if held_keys["shift"] else 0
    move_x = held_keys["d"] - held_keys["a"]   # right=+1, left=-1
    move_z = held_keys["w"] - held_keys["s"]   # forward=+1, back=-1

    # Save position before moving so we can revert on collision
    old_x, old_y, old_z = physics.x, physics.y, physics.z

    # Update the physics
    physics.update(move_x, move_y, move_z, dt)

    # Block movement through solid obstacles
    new_pos = Vec3(physics.x, physics.y, physics.z)
    if is_colliding(new_pos):
        physics.x, physics.y, physics.z = old_x, old_y, old_z
        new_pos = Vec3(old_x, old_y, old_z)

    # Move the drone cube to match the physics position
    drone.position = new_pos

    # Camera follows the drone from behind and above
    camera.position = Vec3(physics.x, physics.y + 5, physics.z - 10)
    camera.look_at(drone)

app.run()
