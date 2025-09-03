"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO: define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME: int = 40
PREPARATION_TIME: int = 2


#TODO: Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(minutes_in_oven: int):
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - minutes_in_oven


#TODO: Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
def preparation_time_in_minutes(layers: int) -> int:
    """preparation time

    Args:
        layers (int): number layers

    Returns:
        int: time in minutes
    """
    return layers * PREPARATION_TIME





#TODO: define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(layers: int, elapsed_bake_time: int):
    """Calculate the elapsed time in minutes

    Args:
        layers (int): the number of layers of the lasagna
        elapsed_bake_time (int): elapsed bake time

    Returns:
        int: elapsed minutes
    """
    return preparation_time_in_minutes(layers) + elapsed_bake_time 



