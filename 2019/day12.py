import sys

DEBUG = bool(getattr(sys, 'gettrace', bool)())

test_data = """<x=-1, y=0, z=2>
<x=2, y=-10, z=-7>
<x=4, y=-8, z=8>
<x=3, y=5, z=-1>"""

data = """<x=3, y=-6, z=6>
<x=10, y=7, z=-9>
<x=-3, y=-7, z=9>
<x=-8, y=0, z=4>"""

lines = data.rstrip().split('\n')

pos = []
vel = []
for line in lines:
    line = line[1:-1]
    xyz = line.split(", ")
    xyz = map(int, (w[2:] for w in xyz))
    pos.append(list(xyz))
    vel.append([0,0,0])


for i in range(1000):
    if DEBUG:
        print("After", i, "steps:")
        for (px, py, pz), (vx, vy, vz) in zip(pos, vel):
            print(f"pos=<x={px:3}, y={py:3}, z={pz:3}>, vel=<x={vx:3}, y={vy:3}, z={vz:3}>")
        print()

    new_vel = []
    for moon_idx in range(len(pos)):
        v = list(vel[moon_idx])
        moon1_pos = pos[moon_idx]
        for moon2_pos in pos:
            for axis in range(3):
                diff = moon2_pos[axis] - moon1_pos[axis]
                if diff > 0:
                    v[axis] += 1
                elif diff < 0:
                    v[axis] -= 1
        new_vel.append(v)
    vel = new_vel
    for moon_idx in range(len(pos)):
        for axis in range(3):
            pos[moon_idx][axis] += vel[moon_idx][axis]

    pe = (sum(map(abs, moon)) for moon in pos)
    ke = (sum(map(abs, moon)) for moon in vel)
    tot_energy = sum(ke * pe for ke, pe in zip(ke, pe))
print(tot_energy)

# todo : x,y,z loops separately



