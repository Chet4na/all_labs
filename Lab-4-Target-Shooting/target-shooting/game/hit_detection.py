"""
hit_detection: figures out whether a click landed on a target.
"""


def check_hit(targets, click_pos):
    """
    Returns the target that was clicked, or None if the click missed
    every target.
    """

    click_x, click_y = click_pos

    for target in targets:
        dx = click_x - target.x
        dy = click_y - target.y

        # Check whether the click is inside the circular target
        distance_squared = dx * dx + dy * dy

        if distance_squared <= target.radius * target.radius:
            return target

    return None