#Sau khi cài đặt các thuật toán kia thì gọi vào đây
from map import mapgrid
from drone import DRONE

#Khởi tạo Drone
drone = DRONE(
    start=(0, 0),
    medicine=10,
    battery=100,
    mapgrid=mapgrid
)
