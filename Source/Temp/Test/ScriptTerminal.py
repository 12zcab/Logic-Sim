# import subprocess
# import importlib

# def SendCommand(Text : str):
#     Text = Checker.CheckInput(Text)

#     Result = subprocess.run(Text, shell=True, Text=True, capture_output=True)
#     if Result.returncode == 0:
#         return Result.stdout.strip()
#     else:
#         return False


# class Checker:
#     @staticmethod
#     def CheckInput(Text : str):
#         if Text.endswith("py"):
#             if importlib.import_module(Text):
#                 return Text
#             else:
#                 False

            



