# import ctypes
# import operator
# import os
# import platform
# import re
# import sys
# import threading
# import time
# import traceback
# import psutil

# OSName = platform.system()

# OPS = {
#     ">": operator.gt,
#     "<": operator.lt,
#     ">=": operator.ge,
#     "<=": operator.le,
#     "==": operator.eq,
#     "!=": operator.ne,
# }

# def MakeCondition(ConditionString: str):
#     Match = re.match(r"^\s*(>=|<=|==|!=|>|<)\s*(-?\d+(?:\.\d+)?)\s*$", ConditionString)
#     if not Match:
#         return None
#     Syntax, Value = Match.groups()
#     Target = float(Value) if "." in Value else int(Value)
#     Function = OPS[Syntax]
#     return lambda val: Function(val, Target)


# class Estimator:
#     def __init__(self, Script, WarningRange: dict, checker=None):
#         self.Script = Script
#         self.WarningRange = WarningRange
#         self.Data = {"Old": False, "Current": False, "Warning": {}}
        
#         if checker is None:
#             self.Checker = Checker(Script)
#             self.Checker.Estimator = self
#         else:
#             self.Checker = checker

#     @property
#     def SetChecker(self):
#         return self.Checker

#     @SetChecker.setter
#     def SetChecker(self, Value):
#         if isinstance(Value, Checker):
#             self.Checker = Value

#     def Compare(self, Name, Value):
#         if Name not in self.WarningRange:
#             return None
#         Condition = self.WarningRange[Name][0]
#         if isinstance(Condition, str):
#             Function = MakeCondition(Condition)
#             if not Function:
#                 return False
#             if Function(Value):
#                 return self.WarningRange[Name][1]
#         return None

#     def Warning(self, Type: str, Value, Time: float):
#         Table = self.Data["Warning"].setdefault(Type, {})
#         Table[Value] = Time
#         print(f"{Type} with value of {Value} at {Time}")


# class Checker:
#     def __init__(self, Script):
#         self.Estimator = None
#         self.Script = Script
#         self.Core = os.getpid()
#         self.Process = psutil.Process(self.Core)
#         self.MainThreadID = threading.main_thread().ident
#         self.CoreID = None
#         self._stop_event = threading.Event()

#     @property
#     def SetEstimator(self):
#         return self.Estimator

#     @SetEstimator.setter
#     def SetEstimator(self, Value):
#         if isinstance(Value, Estimator):
#             self.Estimator = Value

#     def GetCoreID(self):
#         CoreId = None
#         if OSName == "Windows":
#             kernel32 = ctypes.windll.kernel32
#             CoreId = kernel32.GetCurrentProcessorNumber()
#         elif OSName == "Linux":
#             libc = ctypes.CDLL("libc.so.6")
#             CoreId = libc.sched_getcpu()
#         self.CoreID = CoreId
#         return CoreId

#     def Stop(self):
#         self._stop_event.set()

#     def LoopCheck(self, Interval=0.5):
#         if not self.Estimator:
#             return
#         self._stop_event.clear()
        
#         while not self._stop_event.is_set():
#             cpuUsage = self.Process.cpu_percent(interval=Interval)
#             MemoryUsage = self.Process.memory_percent()
            
#             Frame = sys._current_frames().get(self.MainThreadID)
#             if Frame:
#                 Stack = traceback.extract_stack(Frame)
#                 RunningFunction = f"{Stack[-1].name}()"
#             else:
#                 RunningFunction = "Unknown"
                
#             if self.Estimator:
#                 self.Estimator.Compare(RunningFunction, cpuUsage)