# from core import *
# from gui import *
# import sys
# import inspect
# import asyncio
# import time
# import random
# import copy

# Parent = sys.modules[__name__]

# Mains = []
# Seperators = []
# Mix = []

# def ExtractFunction(Parent, Func : str, Variable : dict):
#     try:
#         Function = getattr(Parent, Func)
#     except AttributeError:
#         return print("Invalid Function Input")

#     Signature = inspect.Signature(Function)
#     Param = list(Signature.keys())
#     Missing = object()

#     Kwargs = { 
#         name : var
#         for name, param in Param
#         if (var := getattr(Variable, name, Missing)) is not Missing and
#         (param.annotation is param.empty or isinstance(var, param.annotation))
#     }

#     return [Function, Kwargs]


# class Seperator:
#     def __init__(self, Main : Component, SimBox : SimBox, Purpose : str):
#         self.Main = Main
#         self.SimBox = SimBox

#         try:
#             self.Purpose = getattr(Parent, Purpose)
#         except AttributeError:
#             return print("Incorrect Purpose") 
 

#     def Grouping(self, Name : str , Group : list):
#         self.Name = Name
#         self.Group = Group

#         for Item in Group:
#             if Mains[Item]:
#                 Mix.append([Item, self.Main])

#     def Execute(self, Func, Variables):
#         Execution = Collider.ChangeByCollide(self.Main, self.Group, Func, Variables)
#         return Execution

 
# class Collider: 
#     @staticmethod
#     # All functions outside of this script
#     def ChangeByCollide(Main, Group, function : function, Variables):
#         for Object in Group:
#             asyncio.run(Collider.Checking(Main, Object, function, Variables))

#     @staticmethod 
#     async def Checking(Object1, Object2, Function, Variable):
#         while True:
#             x1 = max(Object1.x1, Object2.x1) 
#             y1 = max(Object1.y1, Object2.y1)
#             x2 = min(Object1.x2, Object2.x2)
#             y2 = min(Object1.y2, Object2.y2)

#             if y1 < y2 and x1 < x2:
#                Collider.UpdateFunction({"Function" : Function, 
#                 "Variable" : [Variable], 
#                 "x1" : x1,
#                 "x2" : x2,
#                 "y1" : y1,
#                 "y2" : y2})
            
#             await asyncio.sleep(0.01)

#     @staticmethod
#     def UpdateFunction(Function, Variable):
#         if isinstance(Function, str):
#             Info = ExtractFunction(Parent, Function, Variable)[0]
#             Variable = Info[1]
#             Function = Info[0]
#             return Function(Variable)

#     @staticmethod
#     def Form2DItem(x1, x2, y1, y2):
#         Height = y2 - y1
#         Width = x2 - x1

#         # Function in node engine
#         Position = [(x2 + x1) * 0.5, (y2 + y1) * 0.5]
#         Creation = 10

#         return Creation

#     @staticmethod
#     def Remove2D(x1, x2, y1, y2):
#         Height = y2 - y1
#         Width = x2 - x1

#         # Function in node engine
#         Destruction = Height * Width

#         return Destruction


# class Mixer: # Simulate Data mixture as part close to each other
#     @staticmethod
#     def InterruptNets(Object1, Object2, x1, x2, y1, y2):
#         Include = (x2-x1/50) * (y2 - y1/50)

#         for net in Object1.Nets:
#             Interference = Object2.Nets[random.randint(0, len(Object2.Nets))].Value
#             if isinstance(net.Value, int) and isinstance(Interference, int):
#                 net.Value = net.Value * Include + net.Value * (1-Include)
#             else:
#                 if Include <= 0.5:
#                     net.Value = Interference

#     @staticmethod
#     def RandomizeNets(Object1, Object2):
#         for net in Object1:
#             net.Value = random.randint(1, 50)

#         for net in Object2:
#             net.Value = random.randint(1, 50)

#     @staticmethod
#     def SwitchNets(Object1, Object2):
#         for net in Object1.Nets:
#             net.Value = Object2.Nets[random.randint(0, len(Object2))]

#         for net in Object2.Nets:
#             net.Value = Object1.Nets[random.randint(0, len(Object1))]


#     @staticmethod
#     def EnhanceNets(Object1, Object2, Change):
#         for net in Object1.Nets:
#             net.Value = net.Value * Change

#         for net in Object2.Nets:
#             net.Value = net.Value * Change

#     @staticmethod
#     def OverrideComponent(Main, Object):
#         NewData = copy.deepcopy(Main)
#         # Function from node engine
#         Object = None
#         return NewData