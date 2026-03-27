import sys
from algebracripto import AlgebraCrypto, Point, Network, AlgebraVisualizer
from algebracripto.exceptions import AlgebraCryptoError

def get_int_input(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_network_input() -> Network:
    while True:
        choice = input("Select Network (1: EVM, 2: SOLANA) [Default 1]: ").strip()
        if choice in ["", "1"]:
            return Network.EVM
        elif choice == "2":
            return Network.SOLANA
        print("Invalid choice. Enter 1 or 2.")

def get_yes_no_input(prompt: str) -> bool:
    while True:
        choice = input(prompt).strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        print("Invalid input. Enter 'y' or 'n'.")

def run_cli():
    wallet_manager = AlgebraCrypto()

    while True:
        print("\n" + "="*35)
        print(" ALGEBRACRIPTO WALLET MANAGER ")
        print("="*35)
        print("1. Create new line wallet")
        print("2. Recover existing line wallet")
        print("3. Exit")
        
        choice = input("\nSelect an option: ")

        if choice == "1":
            print("\n--- CREATING WALLET ---")
            network = get_network_input()
            x0 = get_int_input("Enter your mental X (e.g. day of birth): ")
            y0 = get_int_input("Enter your mental Y (e.g. year of birth): ")
            
            origin = Point(x=x0, y=y0)
            wallet = wallet_manager.create_line_wallet(origin, network)
            
            recovery_pt = wallet.recovery_data["recovery_point"]
            
            print("\n[!] WALLET CREATED SUCCESSFULLY [!]")
            print("WRITE THIS DOWN IN A SAFE PLACE:")
            print(f"Recovery X: {recovery_pt.x}")
            print(f"Recovery Y: {recovery_pt.y}")
            print("-" * 35)
            print(f"Network:     {wallet.keys.network.upper()}")
            print(f"Public Key:  {wallet.keys.public_key}")
            print(f"Private Key: {wallet.keys.private_key}")

            if get_yes_no_input("\nExport visual PDF of your cryptographic path? (y/n): "):
                plotter = AlgebraVisualizer()
                filename = f"wallet_{wallet.keys.network}.pdf"
                plotter.draw_line(
                    origin, 
                    recovery_pt, 
                    title=f"Cypherpunk Wallet ({wallet.keys.network.upper()})", 
                    save_path=filename
                )
                print(f"Visual exported to {filename}")

        elif choice == "2":
            print("\n--- RECOVERING WALLET ---")
            network = get_network_input()
            x0 = get_int_input("Enter your mental X: ")
            y0 = get_int_input("Enter your mental Y: ")
            
            rx = get_int_input("Enter the saved Recovery X: ")
            ry = get_int_input("Enter the saved Recovery Y: ")
            
            origin = Point(x=x0, y=y0)
            recovery_pt = Point(x=rx, y=ry)
            
            try:
                recovered_keys = wallet_manager.recover_line_wallet(origin, recovery_pt, network)
                print("\n[!] WALLET RECOVERED SUCCESSFULLY [!]")
                print(f"Network:     {recovered_keys.network.upper()}")
                print(f"Public Key:  {recovered_keys.public_key}")
                print(f"Private Key: {recovered_keys.private_key}")
                
                if get_yes_no_input("\nExport visual PDF of your recovered path? (y/n): "):
                    plotter = AlgebraVisualizer()
                    filename = f"recovered_wallet_{recovered_keys.network}.pdf"
                    plotter.draw_line(
                        origin, 
                        recovery_pt, 
                        title=f"Recovered Cypherpunk Wallet ({recovered_keys.network.upper()})", 
                        save_path=filename
                    )
                    print(f"Visual exported to {filename}")

            except AlgebraCryptoError as e:
                print(f"\n[X] RECOVERY FAILED: {e}")

        elif choice == "3":
            print("Exiting...")
            sys.exit(0)
            
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    try:
        run_cli()
    except KeyboardInterrupt:
        print("\nProcess interrupted by user. Exiting...")
        sys.exit(0)