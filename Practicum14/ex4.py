N = int(input())
shapes_of_things = {}
for _ in range(N):
    line = input().split()
    shape = line[0]
    things = line[1:]
    shapes_of_things[shape] = things
thing_to_find = input()
for shape, things in shapes_of_things.items():
    if thing_to_find in things:
        print(shape)
