import subprocess
import sys
import os
import time

def run_command(command, cwd, shell=False):
    try:
        subprocess.Popen(command, cwd=cwd, shell=shell)
    except Exception as e:
        print(f"Failed to start {command}: {e}")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(base_dir, "backend")
    frontend_dir = os.path.join(base_dir, "web_dashboard")
    
    # Determine the Python path inside the venv
    if os.name == 'nt': # Windows
        python_path = os.path.join(backend_dir, "venv", "Scripts", "python.exe")
        npm_cmd = "npm.cmd"
        activate_cmd = ["cmd", "/c", "start", "cmd", "/k", "venv\\Scripts\\activate && "]
    else: # Mac/Linux
        python_path = os.path.join(backend_dir, "venv", "bin", "python")
        npm_cmd = "npm"
        activate_cmd = ["gnome-terminal", "--", "bash", "-c"]

    if not os.path.exists(python_path):
        print("❌ ERROR: Virtual environment not found. Please run 'python -m venv venv' in the backend folder first.")
        sys.exit(1)

    print("🚀 Starting AquaSafe Mesh System...")

    # 1. Start the FastAPI Backend
    print("   -> Starting Backend API...")
    if os.name == 'nt':
        # For Windows, open a new command prompt window
        backend_cmd = ["cmd", "/c", "start", "cmd", "/k", f"cd {backend_dir} && title API_BACKEND && venv\\Scripts\\activate && python run.py"]
        subprocess.Popen(backend_cmd)
    else:
        subprocess.Popen([python_path, "run.py"], cwd=backend_dir)
    
    time.sleep(2) # Wait for backend to boot

    # 2. Start the LoRa Simulator
    print("   -> Starting Hardware Simulator...")
    if os.name == 'nt':
        sim_cmd = ["cmd", "/c", "start", "cmd", "/k", f"cd {backend_dir} && title LORA_SIMULATOR && venv\\Scripts\\activate && python lora_simulator.py"]
        subprocess.Popen(sim_cmd)
    else:
        subprocess.Popen([python_path, "lora_simulator.py"], cwd=backend_dir)

    time.sleep(1) # Wait for simulator

    # 3. Start the React Frontend
    print("   -> Starting React Dashboard...")
    if os.name == 'nt':
        frontend_cmd = ["cmd", "/c", "start", "cmd", "/k", f"cd {frontend_dir} && title REACT_FRONTEND && {npm_cmd} run dev"]
        subprocess.Popen(frontend_cmd)
    else:
        subprocess.Popen(["npm", "run", "dev"], cwd=frontend_dir)

    print("\n✅ All systems launched! Check the newly opened terminal windows.")
    print("🌐 Your dashboard should be available at: http://localhost:5173")
    
    time.sleep(3)
    # Optional: Automatically open the browser
    import webbrowser
    webbrowser.open("http://localhost:5173")

if __name__ == "__main__":
    main()