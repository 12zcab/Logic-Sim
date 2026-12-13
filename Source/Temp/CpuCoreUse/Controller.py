# import threading
# import traceback
# import ctypes
# import platform
# import psutil
# import os
# import operator
# import re
# import sys

# OSName = platform.system

# OPS = {
#     ">": operator.gt,
#     "<": operator.lt,
#     ">=": operator.ge,
#     "<=": operator.le,
#     "==": operator.eq,
#     "!=": operator.ne,
# }


# def MakeCondition(ConditionString : str):
#     Match = re.match(r"^\s*(>=|<=|==|!=|>|<)\s*(-?\d+(?:\.\d+)?)\s*$", ConditionString)
#     if not Match:
#         return False

#     Syntax, Value = Match.groups()
#     Target =  float(Value) if "." in Value else int(Value)
#     Function = OPS[Syntax]

#     return lambda val: Function(val, Target)

# class Estimator:  # A constant checker of a script usage in RAM or memmory
#     def __init__(self, Script, WarningRange : dict, checker = False):
#         # Add Checker Later
#         if not checker:
#             self.Checker = Checker(self, Script)
#         self.Script = Script
#         self.Checker = checker
#         self.WarningRange = WarningRange

#         self.Data = {"Old" : False, "Current" : False, "Warning" : {}}
    
#     @property
#     def SetChecker(self):
#         if self.Checker:
#             return self.Checker

#     @SetChecker.setter
#     def SetChecker(self, Value):
#         if not isinstance(Value, Checker):
#             return
#         else:
#             self.Checker = Value

#     def Compare(self, Name, Value):
#         Condition = self.WarningRange[Name][0]
#         if isinstance(Condition, str):
#             Function = MakeCondition(Condition)
#             if not Function:
#                 return False

#         if Function(Value):
#             return self.WarningRange[Name][1]
        
        
#     def Warning(self, Type : str, Value, Time : int):
#        Table = self.Data["Warnning"].setdefault(Type, {})
#        Table[Value] = Time
#        return print(f"{Type} with value of {Value} in {Time}")


# class Checker:
#     def __init__(self, Script):
#         self.Estimator = False
#         self.Script = Script
#         self.Core = os.getpid()
#         self.Process = psutil.Process(self.Core)
#         self.MainThreadID = threading.main_thread().ident

#     @property
#     def SetEstimator(self):
#         return self.Estimator

#     @SetEstimator.setter
#     def SetEstimator(self, Value):
#         if not isinstance(Value, Estimator):
#             return
#         else:
#             self.Estimator = Value

#     def GetCoreID(self):
#         if OSName == "Windows":
#             kerne132 = ctypes.windll.kerne132
#             CoreId = kerne132.GetCurrentProcessorNumber()

#         if OSName == "Linux":
#             libc = ctypes.CDLL("libc.so.6")
#             CoreId = libc.sched_getcpu()

#         self.CoreID = CoreId    

#     async def LoopCheck(self, Switch : bool, Internal = 0.5):
#         if not self.Estimator: return
#         WarningRange = self.Estimator.WarningRange

#         while Switch:
#             cpuUsage = self.Process.cpu_percent(Internal = Internal)
#             MemmoryUsage = self.Process.memory_percent()

#             Frame = sys.__current__frames().get(self.MainThreadID)

#             if Frame:
#                 Stack = traceback.extract_stack(Frame)
#                 RunningFunction = f"{Stack[-1].name}()"
#             else:
#                 RunningFunction = "Unknown"

#             if self.Estimator:
#                 self.Estimator.Compare(RunningFunction, cpuUsage)

    