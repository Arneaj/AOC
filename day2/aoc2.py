def dist_to_next(current: str, next: str) -> int:
    order      = "roygbvroygbv"

    current_id = order.find(current)
    dist       = order[current_id+1:].find(next)

    return dist+1

def find_total_dist(orders: str, initial_pos: str) -> int:
    total_dist  = 0
    current_pos = initial_pos

    for next_pos in orders:
        total_dist += dist_to_next(current_pos, next_pos)
        current_pos = next_pos

    return total_dist


def sort_from_key(orders: str, initial_pos: str) -> str:
    order      = "roygbvroygbvr"
    initial_id = order.find(initial_pos)
    order      = reversed( order[initial_id+1 : initial_id+7] )

    dic        = { o: i for i, o in enumerate(order) }
    key        = lambda c : dic[c]

    return "".join( sorted( orders, key=key ) )


if __name__ == "__main__":
    with open("day2/aoc2.txt") as f:
        orders = f.readline()[:-1]

    total_dist = find_total_dist(orders, 'r')

    print("part 1:", total_dist)

    sorted_orders  = sort_from_key(orders, 'r')
    new_total_dist = find_total_dist(sorted_orders, 'r')

    print("part 2:", new_total_dist)