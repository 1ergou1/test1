dict = {"小智": "皮卡丘", "小霞": "杰尼龟", "小刚": "妙蛙种子"}
print(dict["小智"])
dict["小智"] = "雷丘"
print(dict["小智"])    
del dict["小霞"]  
print(dict.get("小霞"))
for key in dict:
    print(key,dict[key])