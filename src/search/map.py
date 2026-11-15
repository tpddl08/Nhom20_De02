import numpy
import pandas

rf = pandas.read_csv("data/sample/maps.csv")
selectmap="map02"
sampledata = rf[rf["mapid"] == selectmap]

mapsize=21
mapgird = numpy.zeros((mapsize, mapsize), dtype=int)

for i, point in sampledata.iterrows():
    row = int(point["row"])
    col = int(point["col"])
    value = int(point["val"])

    mapgird[row, col] = value
    
print(mapgird)

