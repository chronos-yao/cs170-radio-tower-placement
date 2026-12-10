import argparse
import queue
from pathlib import Path
import sys
from typing import Callable, Dict
from point import Point
from instance import Instance
from solution import Solution
from file_wrappers import StdinFileWrapper, StdoutFileWrapper
def solve_hash(instance: Instance) -> Solution:
    tower = []
    potential_tower_positions = covered_cities(instance)
    potential_tower_positions = sorted(potential_tower_positions, key=lambda k: len(potential_tower_positions[k]), reverse=True)
    while potential_tower_positions:
        new_tower, cities_covered = potential_tower_positions.popitem()
        tower.append(new_tower)
        potential_tower_positions = potential_tower_update(potential_tower_positions, cities_covered)

    return Solution(
        instance=instance,
        towers = tower,
    )
def covered_cities(instance: Instance):
    potential_tower_positions = {}
    for x in range(instance.grid_side_length):
        for y in range(instance.grid_side_length):
            tower_pos = Point(x, y)
            covered = []
            for city in instance.cities:
                if city.distance_obj(Point(x, y)) <= instance.R_s():
                    covered.append(city)
            if len(covered) != 0:
                potential_tower_positions[tower_pos] = covered
    return potential_tower_positions

def potential_tower_update(positions, cities):
    potential_tower_positions = {}
    while positions:
        tower, cities_covered = positions.popitem()
        for city in cities_covered:
            if city in cities:
                cities_covered.remove(city)
        if len(cities_covered) != 0:
            potential_tower_positions[tower] = cities_covered
    return sorted(potential_tower_positions, key=lambda k: len(potential_tower_positions[k]), reverse=True)

def sort_by_values_len(dict):
    dict_len= {key: len(value) for key, value in dict.items()}
    import operator
    sorted_key_list = sorted(dict_len.items(), key=operator.itemgetter(1), reverse=True)
    sorted_dict = [{item[0]: dict[item [0]]} for item in sorted_key_list]
    return sorted_dict
