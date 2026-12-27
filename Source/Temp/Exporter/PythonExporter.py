# from pathlib import Path
# import tomli_w
# import pprint
# import pkgutil


# class Exporter:
#     def __init__(self, Items):
#         self.Items = Items
#         self.Config = {
#             "build_system" : {
#                 "requires" : [],
#                 "build-backend" : None
#             },

#             "project" : {
#                 "name" : None,
#                 "version" : None,
#                 "description" : None,
#                 "readme" : None,
#                 "requires-python" : None, 
#                 "dependencies" : []
#             }
#         }

#         self.Transform()

#     def WriteTOML(self, BuildSystem : dict, project : dict):
#         Build_System = self.Config["build_system"]
#         Project = self.Config["project"]
#         for Key, Item in BuildSystem:
#             if isinstance(Build_System[Key], list):
#                 Build_System[Key].append(Item)
#             else:
#                 Build_System[Key] = Item

#         for Key, Item in project:
#             if isinstance(Build_System[Key], list):
#                 Build_System[Key].append(Item)
#             else:
#                 Build_System[Key] = Item
        

#     def Export(self, Name):
#         TempPath = Path(f"{Name}_pkg")
#         TempPath.mkdir(parents=True, exist_ok=True)

#         Exports = []

#         for TableName, Value in self.Items:
#             VarName = TableName.upper()
#             Code = f"{VarName} =  {pprint.pformat(Value, indent=4)}"

#             (TempPath / f"{VarName}.py").write_text(Code, encoding="utf-8")
#             Exports.append(f"from.{TableName} import {VarName}")


#         (TempPath/ "__init__.py").write_text("\n".join(Exports) + "\n", encoding="utf-8")
