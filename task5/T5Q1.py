# compute new pose of car and convert cone set from global to car frame

from numpy import radians as rad,degrees as deg,cos,sin,array

x0,y0 = 10,5
theta0 = rad(30)
v0 = 5
a = 1
omega = rad(10)
t = 0.2

v1 = v0 + a*t
v_avg = (v0+v1)/2
s = v_avg*t
theta1 = theta0 + omega*t
theta_avg = theta0 + omega*t/2
x1 = x0 + s*cos(theta_avg)
y1 = y0 + s*sin(theta_avg)

print(f"\nInitial pose of car: (x,y,θ) = ({x0:.2f}, {y0:.2f}, {deg(theta0):.2f}°)")
print(f"New pose of the car: (x,y,θ) = ({x1:.2f}, {y1:.2f}, {deg(theta1):.2f}°)")

cones = {
    "B1" : array([12,7]),
    "B2" : array([8,6]),
    "Y1" : array([13,4]),
    "Y2" : array([9,3])
}

def global_to_car_frame(x_car,y_car,theta_car,points):
    rot_mat = array([[cos(theta_car),sin(theta_car)],
                   [-sin(theta_car),cos(theta_car)]])
    transformed = {}
    for cone, point in points.items():
        tran_mat = point-array([x_car, y_car])
        transformed[cone] = rot_mat @ tran_mat
    return transformed

transformed_initial = global_to_car_frame(x0,y0,theta0,cones)
transformed_final = global_to_car_frame(x1,y1,theta1,cones)

print("\nPosition of cones in Car frame:")
print("Initial: ")
for name,pos in transformed_initial.items():
    print(f"{name}: ({pos[0]:.2f}, {pos[1]:.2f})")
print("\nFinal: ")
for name, pos in transformed_final.items():
    print(f"{name}: ({pos[0]:.2f}, {pos[1]:.2f})")