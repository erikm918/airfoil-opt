import pickle
import os

with open(os.path.join("output", "fc_161.pkl"), 'rb') as f:
    airfoil_cp = pickle.load(f)
    
print(f"{type(airfoil_cp)}")
for key, fields in airfoil_cp.items():
    for subkey, value in fields.items():
        print(f"{subkey}")
        file_name = subkey + ".dat"
        
        with open(os.path.join("opt_foil", file_name), 'w') as f:
            for item in value:
                f.write(str(item) + '\n')