import flint

headers = ["src/framework", "config_src/memory/dynamic_symmetric"]
path = "src/parameterizations/lateral/MOM_hor_visc.F90"
project = flint.parse(path, includes=headers)

for module in project.modules:
    for dtype in module.derived_types:
        for v in dtype.variables:
            if "smag" in v.name.lower():
                print(dtype.name, v.name)
