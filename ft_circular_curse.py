from alchemy.grimoire import record_spell
from alchemy.grimoire import validate_ingredients

def main() -> str:
    print("=== Circular Curse Breaking ===")

    print("\ntesting ingredient validation:")
    print(f"validat_ingreidents ('fire air'): {validate_ingredients('fire air')}")
    print(f"validat_ingreidents ('dragon scales'): {validate_ingredients('dragon scales')}")

    print("\nTesting spell recording with validation:")
    print(f"record_spell('Fireball', 'fire air'):{record_spell('Fireball', 'fire air')}")
    print(f"record_spell('Dark Magic', 'shadow'):{record_spell('Dark Magic', 'shadow')}")

    print("\nTesting late import technique:")
    print(f"record_spell('Lighting', 'air'): {record_spell('Lightning', 'air')}")
    
    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")

if __name__ == "__main__":
    main()