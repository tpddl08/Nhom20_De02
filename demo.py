import sys
import time

sys.path.insert(0, "src/search")
from map import mapgird
from drone import DRONE
from astar import astar_search
from greedy import greedy_search
from beam import beam_search
from hill_climbing import hill_climbing_search
import time

#CHỨC NĂNG 1
#Khởi tạo Drone
drone = DRONE(
    start=(0, 0),
    medicine=10,
    battery=30,
    mapgird=mapgird
)

print("CHỨC NĂNG 1")
print("------------")
print(mapgird)
print(f"{'Thuật toán':<20}{'Trạng thái':<20}{'Quãng đường':<20}{'Số lần nạp':<20}{'Thời gian(s)':<20}")
lo_trinh={}
for name, fn in [("Leo đồi", hill_climbing_search),("Tham lam", greedy_search), ("Beam", beam_search)]:
    t0 = time.perf_counter()
    kq = fn(drone)
    tg = time.perf_counter() - t0
    lo_trinh[name]=kq
    print(f"{name:<20}{str(kq['success']):<20}{kq['distance']:<20}{kq.get('refilltime', 0):<20}{tg:<20.4f}")

print("\n","Lộ trình từng thuật toán:")
for name, kq in lo_trinh.items():
    print(f"{name}")
    if kq["success"]:
        print(" -> ".join(str(p) for p in kq["order"]))
    else:
        print("Không có lộ trình:")
    print()

#CHỨC NĂNG 2
print("CHỨC NĂNG 2")
print("------------")
sys.path.insert(0, "src/rules")
from rules import tap_luat
import forward
import backward
import bayes_cpt

#CHỨC NĂNG 3
print("CHỨC NĂNG 3")
print("------------")
sys.path.insert(0, "src/model")
import danh_gia_model

