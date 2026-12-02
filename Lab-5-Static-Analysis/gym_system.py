"""Fitness club class booking ledger.

Books members into classes up to a capacity limit, handles cancellations
and exports the rosters to a JSON file.
"""
import glob
import json
import os

# Global state
class_capacity = {"Yoga": 3, "HIIT": 2, "Spin": 4}
rosters = {}


def book_class(member_id, class_name, attendance_log=None):
    """Book a member into a class. Return True on success, False otherwise."""
    if attendance_log is None:
        attendance_log = []
    if class_name not in class_capacity:
        print("Unknown class:", class_name)
        return False
    roster = rosters.setdefault(class_name, [])
    if len(roster) >= class_capacity[class_name]:
        print("Class full:", class_name)
        return False
    roster.append(member_id)
    attendance_log.append(f"{member_id} -> {class_name}")
    return True


def cancel_booking(member_id, class_name):
    """Remove a member from a class roster, if they are booked."""
    try:
        rosters[class_name].remove(member_id)
    except (KeyError, ValueError):
        print("Nothing to cancel")


def set_capacity(class_name, seats):
    """Set the capacity of a class. Negative capacities are rejected."""
    if seats < 0:
        print("Invalid capacity for", class_name, ":", seats)
        return False
    class_capacity[class_name] = seats
    return True


def add_members(class_name, count):
    """Book `count` walk-in guests into a class."""
    for i in range(count):
        book_class("GUEST-" + str(i), class_name)


def export_roster(file="gym_schedule.json"):
    """Write all rosters to a JSON file."""
    with open(file, "w", encoding="utf-8") as handle:
        json.dump(rosters, handle)


def clear_old_exports(prefix="old_"):
    """Delete previously archived JSON exports starting with `prefix`."""
    for path in glob.glob(prefix + "*.json"):
        os.remove(path)


def show_rosters():
    """Print every class roster."""
    for class_name, members in rosters.items():
        print(class_name, ":", ", ".join(str(m) for m in members))


def main():
    """Run the demo booking scenario."""
    book_class("M1", "Yoga")
    book_class("M2", "Yoga")
    book_class("M3", "Yoga")
    book_class("M4", "Yoga")
    book_class(55, "HIIT")
    book_class("M5", "Pilates")
    set_capacity("Spin", -2)
    add_members("Spin", 3)
    cancel_booking("M9", "Boxing")
    answer = input("How many walk-in guests for HIIT? (Enter for 1): ") or "1"
    try:
        guests = int(answer)
    except ValueError:
        print("Not a number, using 1 guest")
        guests = 1
    add_members("HIIT", guests)
    clear_old_exports()
    export_roster()
    show_rosters()


if __name__ == "__main__":
    main()
