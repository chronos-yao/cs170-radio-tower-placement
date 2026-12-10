"""Solves an instance.

Modify this file to implement your own solvers.

For usage, run `python3 solve.py --help`.
"""

import argparse
import math
import queue
import random
from pathlib import Path
import sys
from typing import Callable, Dict
from point import Point
from instance import Instance
from solution import Solution
from file_wrappers import StdinFileWrapper, StdoutFileWrapper
import heapq


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


from typing import Union, List

'''Hashmap implementation refers to https://codereview.stackexchange.com/questions/232970/hashmap-in-python'''
class HashMap:

    def __init__(self):
        self.capacity = 16
        self.map = {}

    def clear(self) -> None:
        """
        Clears all the entries into this hashmap

        :return: None
        """
        self.map = {}

    def contains_key(self, key: object) -> bool:
        """
        Returns if the map contains the passed key

        :param key -> object: Value to check residency in map keyset

        :return bool: True if "key" in map keyset, False otherwise
        """
        return key in self.map.keys()

    def contains_value(self, value: object) -> bool:
        """
        Returns if the map contains the passed value

        :param value -> object: Value to check residency in map valueset

        :return bool: True if "value" in map valueset, False otherwise
        """
        return value in self.map.values()

    def entry_set(self) -> set:
        """
        Returns a set of the hashmap

        :return set: A set representation of the map
        """
        return set(self.map)

    def get(self, key: object) -> Union[object, None]:
        """
        Returns the value at the passed key, None if not present

        :param key -> object: Key to retrieve value in map

        :return Union[object, None]: value at "key", None if key is not present in map
        """
        return self.map[key] if key in self.map.keys() else None

    def get_or_default(self, key: object, default_value: object) -> object:
        """
        Returns the value at the passed key, or default_value if not present

        :param key -> object: Key to retrieve value in map\n
        :param default_value -> object: Value to return if key is not present in map

        :return object: Value associated with "key", "default_value" otherwise
        """
        return self.map[key] if key in self.map.keys() else default_value

    def is_empty(self) -> bool:
        """
        Returns if the map has no key-value entries

        :return bool: True if map isn't empty, False otherwise
        """
        return self.map != {}

    def key_set(self) -> set:
        """
        Returns a set of all the keys

        :return set: Set of all keys in map
        """
        return set(self.map.keys())

    def put(self, key: object, value: object) -> object:
        """
        Adds the key-value pair to the map, returning the value

        :param key -> object: Key to add to set\n
        :param value -> object: Value to add to set

        :return object: "value" passed
        """
        self.map[key] = value
        return value

    def remove(self, key: object) -> Union[object, None]:
        """
        Removes the mapping for the passed key, returning the value

        :param key -> object: Key to retrieve value from map

        :return object: Value associated with "key", None if key not in map keyset
        """
        if key in self.map.keys():
            value = self.map[key]
            del self.map[key]
            return value
        return None

    def size(self) -> int:
        """
        Returns the size of the hashmap

        :return int: Size of map
        """
        return len(self.map)

    def values(self) -> List[object]:
        """
        Returns a list of the values in the hashmap

        :return List[object]: List of values in map
        """
        return list(self.map.values())

'''priority queue implementation refers to https://www.geeksforgeeks.org/priority-queue-in-python/'''
class PriorityQueue(object):
    def __init__(self):
        self.queue = []

    def __str__(self):
        return ' '.join([str(i) for i in self.queue])

    # for checking if the queue is empty
    def isEmpty(self):
        return len(self.queue) == 0

    # for inserting an element in the queue
    def insert(self, data):
        self.queue.append(data)

    # for popping an element based on Priority
    def delete(self):
        try:
            max_val = 0
            for i in range(len(self.queue)):
                if self.queue[i][0] > self.queue[max_val][0]:
                    max_val = i
            item = self.queue[max_val]
            del self.queue[max_val]
            return item
        except IndexError:
            print()
            exit()
## naive solution
def solve_naive(instance: Instance) -> Solution:
    return Solution(
        instance=instance,
        towers=instance.cities,
    )
'''def solve_hash(instance: Instance) -> Solution:
    tower = []
    potential_tower_positions = covered_cities(instance)
    potential_tower_positions = dict[sorted(potential_tower_positions, key=lambda k: len(potential_tower_positions[k]), reverse=True)]
    while potential_tower_positions:
        #new_tower, cities_covered = potential_tower_positions.popitem()
        new_tower = potential_tower_positions.keys()[0]
        cities_covered = potential_tower_positions.pop(new_tower)
        tower.append(new_tower)
        potential_tower_positions = potential_tower_update(potential_tower_positions, cities_covered)

    return Solution(
        instance=instance,
        towers=tower,
    )
def covered_cities(instance: Instance):
    potential_tower_positions = {}
    for x in range(instance.grid_side_length):
        for y in range(instance.grid_side_length):
            tower_pos = Point(x, y)
            covered = []
            for city in instance.cities:
                if city.distance_obj(Point(x, y)) <= instance.R_s:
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
    return sorted_dict'''

### approach 2
def coverableByTower(x, y, radius, dimension) -> list[Point]:
    coverable_points = []
    for i in range(x - radius, x + radius + 1):
        for j in range(y - radius, y + radius + 1):
            if i >= 0 and i < dimension and j>= 0 and j < dimension:
                if((i-x)**2 + (j-y)**2)**(1/2) <= radius:
                    coverable_points.append(Point(i, j))
    return coverable_points

def potential_penalty(instance: Instance, p: Point, towers: list[Point]):
    """Computes the penalty for this solution."""
    if len(towers) == 0:
        return 1
    penalty = 0
    for t in towers:
        num_overlaps = 0
        if Point.distance_obj(p, t) <= instance.penalty_radius:
            num_overlaps += 1
        penalty += 170 * math.exp(0.17 * num_overlaps)
    return penalty
def solve_greedy(instance: Instance) -> Solution:
    towers = []
    cities_hm = HashMap()
    towers_hm = HashMap()
    pq = PriorityQueue()
    scores = HashMap()
    covered = len(instance.cities)
    for city in instance.cities:
        canCover = coverableByTower(city.x, city.y, instance.coverage_radius, instance.D)
        for location in canCover:
            if not cities_hm.get(city):
                cities_hm.put(city, [location])
            else:
                cities_hm.put(city, cities_hm.get(city) + [location])
            if not towers_hm.get(location):
                towers_hm.put(location, [city])
                pq.insert([1, location])
                scores.put(location, 1)
            else:
                pq.queue.remove([len(towers_hm.get(location)), location])
                towers_hm.put(location, towers_hm.get(location) + [city])
                scores.remove(location)
                scores.put(location, len(towers_hm.get(location)))
                pq.insert([scores.get(location), location])
    while not covered <= 0:
        if not len(towers) == 0:
            for t in towers_hm.key_set():
                potential = potential_penalty(instance, t, towers)
                old = scores.get(t)
                scores.remove(t)
                scores.put(t, (len(towers_hm.get(t)))/potential)
                pq.queue.remove([old, t])
                pq.insert([scores.get(t), t])
        chosenTower = pq.delete()
        print(chosenTower)
        covered = covered- len(towers_hm.get(chosenTower[1]))
        towers.append(chosenTower[1])
        citiesCovered = towers_hm.get(chosenTower[1])
        towersToDecrease = []
        for c in citiesCovered:
            towersToDecrease.extend(cities_hm.get(c))
            cities_hm.remove(c)
        for t in towersToDecrease:
            if (not t in towers):
                city_list = towers_hm.get(t)
                copy = city_list
                original = len(copy)
                for i in copy:
                    if i in citiesCovered:
                        city_list.remove(i)
                towers_hm.remove(chosenTower[1])
    return Solution(
        instance=instance,
        towers=towers,
    )

def solve_combination(instance: Instance) -> Solution:
    towers = []
    cities_hm = HashMap()
    towers_hm = HashMap()
    pq = PriorityQueue()
    scores = HashMap()
    covered = len(instance.cities)
    for city in instance.cities:
        canCover = coverableByTower(city.x, city.y, instance.coverage_radius, instance.D)
        for location in canCover:
            if not cities_hm.get(city):
                cities_hm.put(city, [location])
            else:
                cities_hm.put(city, cities_hm.get(city) + [location])
            if not towers_hm.get(location):
                towers_hm.put(location, [city])
                pq.insert([1, location])
            else:
                pq.queue.remove([len(towers_hm.get(location)), location])
                towers_hm.put(location, towers_hm.get(location) + [city])
                pq.insert([len(towers_hm.get(location)), location])
    if (len(instance.cities) >= 15 and len(instance.cities) <= 25):
        num = 3
    elif (len(instance.cities) >= 45 and len(instance.cities) <= 55):
        num = 5
    elif (len(instance.cities) >= 195 and len(instance.cities) <= 205):
        num = 7
    while not covered <= 0:
        if len(towers) <= num:
            chosenTower = pq.delete()
            print(chosenTower)
            covered -= chosenTower[0]
            towers.append(chosenTower[1])
            citiesCovered = towers_hm.get(chosenTower[1])
            towersToDecrease = []
            for c in citiesCovered:
                towersToDecrease.extend(cities_hm.get(c))
                cities_hm.remove(c)
            for t in towersToDecrease:
                if (not t in towers):
                    city_list = towers_hm.get(t)
                    copy = city_list
                    original = len(copy)
                    for i in copy:
                        if i in citiesCovered:
                            city_list.remove(i)
                    if (not t.x == chosenTower[1].x or not t.y == chosenTower[1].y):
                        pq.queue.remove([original, t])
                        pq.insert([len(city_list), t])
                    towers_hm.remove(chosenTower[1])
        else:
            break
    for t in towers_hm.key_set():
        scores.put(t, len(towers_hm.get(t)))
    while not covered <= 0:
        if not len(towers) == 0:
            for t in towers_hm.key_set():
                potential = potential_penalty(instance, t, towers)
                old = scores.get(t)
                scores.remove(t)
                scores.put(t, (len(towers_hm.get(t))**100)/potential)
                pq.queue.remove([old, t])
                pq.insert([scores.get(t), t])
        chosenTower = pq.delete()
        print(chosenTower)
        covered = covered- len(towers_hm.get(chosenTower[1]))
        towers.append(chosenTower[1])
        citiesCovered = towers_hm.get(chosenTower[1])
        towersToDecrease = []
        for c in citiesCovered:
            towersToDecrease.extend(cities_hm.get(c))
            cities_hm.remove(c)
        for t in towersToDecrease:
            if (not t in towers):
                city_list = towers_hm.get(t)
                copy = city_list
                original = len(copy)
                for i in copy:
                    if i in citiesCovered:
                        city_list.remove(i)
                towers_hm.remove(chosenTower[1])

    return Solution(
        instance=instance,
        towers=towers,
    )
def sa_attempt(instance: Instance) -> Solution:
    towers = []
    cities_hm = HashMap()
    towers_hm = HashMap()
    pq = PriorityQueue()
    covered = len(instance.cities)
    for city in instance.cities:
        canCover = coverableByTower(city.x, city.y, instance.coverage_radius, instance.D)
        for location in canCover:
            if not cities_hm.get(city):
                cities_hm.put(city, [location])
            else:
                cities_hm.put(city, cities_hm.get(city) + [location])
            if not towers_hm.get(location):
                towers_hm.put(location, [city])
                pq.insert([1, location])
            else:
                pq.queue.remove([len(towers_hm.get(location)), location])
                towers_hm.put(location, towers_hm.get(location) + [city])
                pq.insert([len(towers_hm.get(location)), location])

    while not covered <= 0:
        best = pq.delete()
        pq.insert([len(towers_hm.get(best[1])), best[1]])
        best_eval = len(towers_hm.get(best[1]))/potential_penalty(instance, best[1], towers)
        curr, curr_eval = best, best_eval
        for i in range(min(len(towers_hm.key_set()), 100)):
            candidates = towers_hm.key_set()
            newSolution = random.choice(list(candidates))
            #print(newSolution)
            candidate_eval = len(towers_hm.get(newSolution))/potential_penalty(instance, newSolution, towers)
            cost = curr_eval - candidate_eval
            if cost >= 0:
                curr = newSolution
            else:
                if random.uniform(0, 1) < 1/10:
                    curr = newSolution
        chosen = curr
        covered -= len(towers_hm.get(chosen))
        towers.append(chosen)
        citiesCovered = towers_hm.get(chosen)
        towersToDecrease = []
        print(chosen)
        pq.queue.remove([len(towers_hm.get(chosen)), chosen])
        for c in citiesCovered:
            towersToDecrease.extend(cities_hm.get(c))
            cities_hm.remove(c)
        for t in towersToDecrease:
            if (not t in towers):
                city_list = towers_hm.get(t)
                copy = city_list
                for i in copy:
                    if i in citiesCovered:
                        city_list.remove(i)
                pq.insert([len(city_list), t])
                towers_hm.remove(chosen)
    return Solution(
        instance=instance,
        towers=towers,
    )
    '''towers = []
    cities_hm = HashMap()
    towers_hm = HashMap()
    pq = PriorityQueue()
    covered = len(instance.cities)
    for city in instance.cities:
        canCover = coverableByTower(city.x, city.y, instance.coverage_radius, instance.D)
        for location in canCover:
            if not cities_hm.get(city):
                cities_hm.put(city, [location])
            else:
                cities_hm.put(city, cities_hm.get(city) + [location])
            if not towers_hm.get(location):
                towers_hm.put(location, [city])
                pq.insert([1, location])
            else:
                pq.queue.remove([len(towers_hm.get(location)), location])
                towers_hm.put(location, towers_hm.get(location) + [city])
                pq.insert([len(towers_hm.get(location)), location])
    while not covered <= 0:
        for i in towers_hm.key_set():
            potential = potential_penalty(instance, i, towers)
            for j in range(len(pq.queue) - 1):
                if pq.queue[j][1].x == i.x and pq.queue[j][1].y == i.y:
                    pq.queue.remove([pq.queue[j][0], i])
            pq.insert([len(towers_hm.get(i))/potential, i])
        chosenTower = pq.delete()
        covered -= chosenTower[0]
        towers.append(chosenTower[1])
        citiesCovered = towers_hm.get(chosenTower[1])
        towersToDecrease = []
        for c in citiesCovered:
            towersToDecrease.extend(cities_hm.get(c))
            cities_hm.remove(c)
        for t in towersToDecrease:
            if (not t in towers):
                city_list = towers_hm.get(t)
                copy = city_list
                for i in copy:
                    if i in citiesCovered:
                        city_list.remove(i)
                towers_hm.remove(chosenTower[1])


    return Solution(
        instance=instance,
        towers=towers,
    )'''


def solve_greedy_without_penalty(instance: Instance) -> Solution:
    towers = []
    cities_hm = HashMap()
    towers_hm = HashMap()
    pq = PriorityQueue()
    covered = len(instance.cities)
    for city in instance.cities:
        canCover = coverableByTower(city.x, city.y, instance.coverage_radius, instance.D)
        for location in canCover:
            if not cities_hm.get(city):
                cities_hm.put(city, [location])
            else:
                cities_hm.put(city, cities_hm.get(city) + [location])
            if not towers_hm.get(location):
                towers_hm.put(location, [city])
                pq.insert([1, location])
            else:
                pq.queue.remove([len(towers_hm.get(location)), location])
                towers_hm.put(location, towers_hm.get(location) + [city])
                pq.insert([len(towers_hm.get(location)), location])
    while not covered <= 0:
        chosenTower = pq.delete()
        covered -= chosenTower[0]
        towers.append(chosenTower[1])
        citiesCovered = towers_hm.get(chosenTower[1])
        towersToDecrease = []
        for c in citiesCovered:
            towersToDecrease.extend(cities_hm.get(c))
            cities_hm.remove(c)
        for t in towersToDecrease:
            if (not t in towers):
                city_list = towers_hm.get(t)
                copy = city_list
                original = len(copy)
                for i in copy:
                    if i in citiesCovered:
                        city_list.remove(i)
                if (not t.x == chosenTower[1].x or not t.y == chosenTower[1].y):
                    pq.queue.remove([original, t])
                    pq.insert([len(city_list), t])
                towers_hm.remove(chosenTower[1])
    return Solution(
        instance=instance,
        towers=towers,
    )
SOLVERS: Dict[str, Callable[[Instance], Solution]] = {
    "naive": solve_naive,
    "no_penalty":solve_greedy_without_penalty,
    "greedy": solve_greedy,
    "sa": sa_attempt,
    "combine": solve_combination,
}
# You shouldn't need to modify anything below this line.
def infile(args):
    if args.input == "-":
        return StdinFileWrapper()

    return Path(args.input).open("r")

def outfile(args):
    if args.output == "-":
        return StdoutFileWrapper()

    return Path(args.output).open("w")

def main(args):
    with infile(args) as f:
        instance = Instance.parse(f.readlines())
        solver = SOLVERS[args.solver]
        solution = solver(instance)

        assert solution.valid()
        with outfile(args) as g:
            print("# Penalty: ", solution.penalty(), file=g)
            solution.serialize(g)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Solve a problem instance.")
    parser.add_argument("input", type=str, help="The input instance file to "
                        "read an instance from. Use - for stdin.")
    parser.add_argument("--solver", required=True, type=str,
                        help="The solver type.", choices=SOLVERS.keys())
    parser.add_argument("output", type=str, 
                        help="The output file. Use - for stdout.", 
                        default="-")
    main(parser.parse_args())

#cite https://stackoverflow.com/questions/8703496/hash-map-in-python
#cite
