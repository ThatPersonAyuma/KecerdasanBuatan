class FuzzyObject:
    def __init__(self, s:float, p:float, e:float, n:str):
        self.name = n
        self.start = s
        self.peak = p
        self.end = e 
    def CalFuzz(self, target: float)->float:
        if target > self.peak:
            if (self.end == self.peak):
                r = 1
            else:
                temp = self.end - target
                r = temp/(self.end-self.peak) if temp > 0 else 0
        elif target < self.peak:
            if (self.start == self.peak):
                r = 1
            else:
                temp = target - self.start
                r = temp/(self.peak-self.start) if temp > 0 else 0
        else:
            r = 1
        return r
    
class FuzzyLogic:
    def __init__(self,peaks: dict[str,float]):
        if len(peaks)==0:
            raise ValueError("Len of peaks cant be zero")
        index = 0
        keys = list(peaks.keys())
        pl: list[FuzzyObject] = []
        while(index<len(keys)):
            s,p,e = 0,0,0
            if (index==0):
                s = peaks[keys[index]]
            else:
                s = peaks[keys[index-1]]
            if (index==len(keys)-1):
                e = peaks[keys[index]]
            else:
                e = peaks[keys[index+1]]
            p=peaks[keys[index]]
            pl.append(FuzzyObject(s,p,e,keys[index]))
            index+=1
        self.objs: list[FuzzyObject] = pl
    def CalFuzz(self, target: float)->dict[str, float]:
        result: dict[str, float] = {}
        for fo in self.objs:
            result.update({fo.name:fo.CalFuzz(target)})
        return result

def Defuzzy(fuzz:dict[str,float])->float:
    result = 0
    for key in fuzz:
        match key:
            case "Dingin":
                result+=(40*fuzz[key])
            case "Normal":
                result+=(60*fuzz[key])
            case "Panas":
                result+=(80*fuzz[key])
            case _:
                raise KeyError(f"Not accepted key of {key}")
    return result/sum(list(fuzz.values()))

def main():
    Digin = 15
    Normal = 30
    Panas = 45
    FL = FuzzyLogic({"Dingin":Digin,"Normal":Normal,"Panas":Panas})
    DA = FL.CalFuzz(35)
    print(f"Derajat keanggotaan: {DA}")
    print(f"Nilai defuzzifikasi: {Defuzzy(DA)}")
if __name__ == "__main__":
    main()