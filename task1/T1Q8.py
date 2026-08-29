#Q8. Consider a CSV ( cones.csv ) with cone id, x, y, colour (blue or yellow) per row.
#Sort the rows by distance from the origin. Write two new CSVs, one per colour, keeping the sorted order.
#Then find the midpoint between every blue cone and its nearest yellow cone and write those midpoints to centreline.csv.

import pandas as pd

cones = pd.read_csv('cones.csv')
cones["distance"] = round((cones["x"]**2 + cones["y"]**2),4)
cones_sorted = cones.sort_values(by="distance")

#print(cones_sorted)

cones_blue = cones_sorted[cones_sorted["color"]=="blue"]
cones_yellow = cones_sorted[cones_sorted["color"]=="yellow"]

cones_blue.to_csv("blue_cones.csv",index=False)
cones_yellow.to_csv("yellow_cones.csv",index=False)

midpoints=[]

for blue in cones_blue.values:
    min_dist = float("inf")
    nearest = None
    for yellow in cones_yellow.values:
        dist = (blue[1]-yellow[1])**2 + (blue[2]-yellow[2])**2

        if dist<min_dist:
            min_dist=dist
            nearest=yellow
    x=round((blue[1] + nearest[1])/2,4)
    y=round((blue[2] + nearest[2])/2,4)

    midpoints.append([x, y])
centreline = pd.DataFrame(midpoints, columns=["x", "y"])
centreline.to_csv("centreline.csv")