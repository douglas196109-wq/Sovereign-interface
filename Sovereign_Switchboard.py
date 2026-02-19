import os

def display_menu():
    sectors = [
        "Agriculture (Bee/Soil Forensic)", 
        "Infrastructure (Concrete/Steel)", 
        "Logistics (Supply Chain)", 
        "Energy (Renewable Yield)", 
        "Water (Purity/Recharge)", 
        "Waste (Circular Economy)", 
        "Manufacturing (Material Audit)", 
        "Forestry (Carbon Density)", 
        "Healthcare (Cold Chain)", 
        "Finance (ESG/Green Bonds)"
    ]
    
    print("=========================================")
    print("   SOVEREIGN DETERMINISTIC TRUTH ENGINE  ")
    print("=========================================")
    print("Select Industry Sector for Validation:")
    
    for i, sector in enumerate(sectors, 1):
        print(f"{i}. {sector}")
    
    print(f"{len(sectors) + 1}. Exit")
    print("=========================================")
    
    selection = input(f"Enter Selection [1-{len(sectors) + 1}]: ")
    return selection, sectors

selection, sectors = display_menu()

if selection.isdigit() and 1 <= int(selection) <= 10:
    print(f"\n[SYSTEM] Initializing Level 5 Braid for {sectors[int(selection)-1]}...")
    print("[SYSTEM] Accessing Vault Internal for Deterministic Coefficients...")
elif selection == "11":
    print("Exiting Sovereign System.")
else:
    print("Invalid Selection.")
