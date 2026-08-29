#Q7. Let (x,y) be a point in 2D space. Given a list of coordinates,
#write a sort function that sorts them by proximity to a reference point given by the user that is not in the list.
#Eg list [(0,1),(0,3),(1,2)] , reference (0,0) , output [(0,1),(1,2),(0,3)]

def sort_coords(ref_coords, points):
    def dist(coords):
        a, b = coords
        rx, ry = ref_coords
        return (a - rx)**2 + (b - ry)**2

    return sorted(points, key=dist)

n = int(input("Enter number of points: "))
points = []
for i in range(n):
    x, y = map(int, input(f"Enter coordinates of point {i + 1} (x y): ").split())
    points.append((x, y))

ref_x, ref_y = map(int, input("Enter reference point (x y): ").split())
ref_point = (ref_x, ref_y)

sorted_points = sort_coords(ref_point, points)
print("\nCoordinates sorted by proximity:")
for point in sorted_points:
    print(point)