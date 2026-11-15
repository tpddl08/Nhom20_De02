class DRONE:
    def __init__(self, start, medicine, battery, mapgird, k=10, p=30):
        self.map = mapgird
        self.maxmedicine = k
        self.maxbattery = p
        self.targets={
            (r,c)
            for r in range(self.map.shape[0])
            for c in range(self.map.shape[1])
            if self.map[r,c] in (-1,-2,-3) #Lúa bị bệnh theo mức độ
        }

        self.rootstate ={
            "position": start,
            "medicine": medicine,
            "battery":battery,
            "completed": set()
        }

        self.actions={
            "UP": (-1,0),
            "DOWN": (1,0),
            "LEFT": (0,-1),
            "RIGHT": (0,1)
        }

    def isgoal(self,state):
        return(
            state["completed"]==self.targets
            and state["position"]==self.rootstate["position"]
        )

    def gennextstate(self, state):
        nextstates=[]
        row,col=state["position"]

        if state["battery"]>0:
            for dr,dc in self.actions.values():
                pos=(row+dr,col+dc)
                r,c=pos

                if (0 <= r < self.map.shape[0]
                    and 0 <= c < self.map.shape[1]
                    and self.map[r,c]!=2): #2 là chướng ngại vật

                    nextstates.append({
                        "position": pos,
                        "medicine": state["medicine"],
                        "battery": state["battery"] - 1,
                        "completed": state["completed"].copy()
                    })

        if self.map[row, col] == 1 and (state["battery"] < self.maxbattery or state["medicine"] <self.maxmedicine): #1 là trạm sạc và nạp thuốc
            nextstates.append({
                "position": state["position"],
                "medicine": self.maxmedicine, #Thuốc đầy ngay lập tức
                "battery": self.maxbattery, #Giả định đầy pin ngay lập tức
                "completed": state["completed"].copy()
            })

        if (state["position"] in self.targets
            and state["position"] not in state["completed"]
            and state["medicine"]>0):

            nextstates.append({
                "position": state["position"],
                "medicine":state["medicine"]-1,
                "battery": state["battery"],
                "completed": state["completed"] | {state["position"]}
            })

        return nextstates

    def cost(self,state,nextstate):
        r1,c1 = state["position"]
        r2,c2 = nextstate["position"]
        return abs(r1-r2) + abs(c1-c2)

    def heuristic(self,state):
        remaining=self.targets - state["completed"]
        start=self.rootstate["position"]
        position=state["position"]

        if not remaining:
            return abs(position[0]-start[0]) + abs(position[1]-start[1])

        points=remaining | {position, start}
        visited={position}
        total=0
        while visited!=points:
            dist,nearest=min(
                (abs(a[0]-b[0])+abs(a[1]-b[1]), b)
                for a in visited
                for b in points - visited
            )
            total+=dist
            visited.add(nearest)
        return total
