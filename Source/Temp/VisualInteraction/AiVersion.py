# from core import *
# from gui import *
# import sys
# import inspect
# import asyncio
# import time
# import math
# import random
# from typing import Callable, Union

# Parent = sys.modules[__name__]

# Mains = []
# Seperators = []
# Mix = []


# def ExtractFunction(Parent, Func: str, Variable: dict):
#     try:
#         Function = getattr(Parent, Func)
#     except AttributeError:
#         print(f"Invalid Function Input: {Func}")
#         return None

#     Signature = inspect.signature(Function)
#     Missing = object()

#     Kwargs = {}
#     for name, param in Signature.parameters.items():
#         var = Variable.get(name, Missing)
#         if var is not Missing:
#             if param.annotation is param.empty:
#                 Kwargs[name] = var
#             else:
#                 try:
#                     if isinstance(var, param.annotation):
#                         Kwargs[name] = var
#                 except TypeError:
#                     # Fallback for complex typing annotations (e.g., list[int])
#                     Kwargs[name] = var

#     return [Function, Kwargs]


# class Seperator:
#     def __init__(self, Main: Component, SimBox: SimBox, Purpose: str):
#         self.Main = Main
#         self.SimBox = SimBox
#         self.Name = ""
#         self.Group = []

#         try:
#             self.Purpose = getattr(Parent, Purpose)
#         except AttributeError:
#             print(f"Incorrect Purpose: {Purpose}")
#             self.Purpose = None

#     def Grouping(self, Name: str, Group: list):
#         self.Name = Name
#         self.Group = Group

#         for Item in Group:
#             if Item in Mains:
#                 Mix.append([Item, self.Main])

#     def Execute(self, Func: Union[str, Callable], Variables: dict):
#         return Collider.ChangeByCollide(self.Main, self.Group, Func, Variables)


# class Collider:
#     @staticmethod
#     def ChangeByCollide(Main, Group: list, function: Union[str, Callable], Variables: dict):
#         async def RunAll():
#             Tasks = [
#                 Collider.Checking(Main, Object, function, Variables)
#                 for Object in Group
#             ]
#             await asyncio.gather(*Tasks)

#         asyncio.run(RunAll())

#     @staticmethod
#     async def Checking(Object1, Object2, Function: Union[str, Callable], Variable: dict):
#         while True:
#             x1 = max(Object1.x1, Object2.x1)
#             y1 = max(Object1.y1, Object2.y1)
#             x2 = min(Object1.x2, Object2.x2)
#             y2 = min(Object1.y2, Object2.y2)

#             if y1 < y2 and x1 < x2:
#                 Context = {
#                     **Variable,
#                     "Object1": Object1,
#                     "Object2": Object2,
#                     "x1": x1,
#                     "x2": x2,
#                     "y1": y1,
#                     "y2": y2
#                 }
#                 Collider.UpdateFunction(Function, Context)

#             await asyncio.sleep(0.01)

#     @staticmethod
#     def UpdateFunction(Function: Union[str, Callable], Variable: dict):
#         if isinstance(Function, str):
#             Info = ExtractFunction(Parent, Function, Variable)
#             if Info is None:
#                 return None
#             FuncObj, Kwargs = Info
#             return FuncObj(**Kwargs)

#         elif callable(Function):
#             Signature = inspect.signature(Function)
#             Kwargs = {
#                 name: Variable[name]
#                 for name in Signature.parameters
#                 if name in Variable
#             }
#             return Function(**Kwargs)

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


# class Mixer:  # Simulate Data mixture as parts get close to each other
#     @staticmethod
#     def InterruptNets(Object1, Object2, x1, x2, y1, y2):
#         if not Object2.Nets:
#             return

#         Include = ((x2 - x1) / 50) * ((y2 - y1) / 50)

#         for net in Object1.Nets:
#             Interference = random.choice(Object2.Nets).Value
#             if isinstance(net.Value, (int, float)) and isinstance(Interference, (int, float)):
#                 net.Value = net.Value * Include + Interference * (1 - Include)
#             else:
#                 if Include <= 0.5:
#                     net.Value = Interference

#     @staticmethod
#     def RandomizeNets(Object1, Object2):
#         for net in Object1.Nets:
#             net.Value = random.randint(1, 50)

#         for net in Object2.Nets:
#             net.Value = random.randint(1, 50)

#     @staticmethod
#     def SwitchNets(Object1, Object2):
#         if Object2.Nets:
#             for net in Object1.Nets:
#                 net.Value = random.choice(Object2.Nets).Value

#         if Object1.Nets:
#             for net in Object2.Nets:
#                 net.Value = random.choice(Object1.Nets).Value

#     @staticmethod
#     def EnhanceNets(Object1, Object2, Change):
#         for net in Object1.Nets:
#             net.Value = net.Value * Change

#         for net in Object2.Nets:
#             net.Value = net.Value * Change