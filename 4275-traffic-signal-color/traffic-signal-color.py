class Solution:
  def trafficSignal(self, timer: int) -> str:
    if timer == 0:
      return "Green"
    elif timer == 30:
      return "Orange"
    elif 30 < timer <= 90:
      return "Red"
    # If no conditions have been satisfied it's invalid.
    return "Invalid"