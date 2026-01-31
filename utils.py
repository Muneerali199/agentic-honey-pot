import os
import sys
import subprocess

def run_setup():
    """Run the setup script to initialize project directories"""
    print("Running setup script...")
    subprocess.run([sys.executable, "setup.py"])

def install_dependencies():
    """Install required Python packages"""
    print("Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def run_tests():
    """Run the API tests"""
    print("Running API tests...")
    subprocess.run([sys.executable, "test_api.py"])

def start_server():
    """Start the Flask server"""
    print("Starting the server...")
    subprocess.run([sys.executable, "app.py"])

def main():
    """Main function to handle command-line arguments"""
    if len(sys.argv) < 2:
        print("Usage: python utils.py [setup|install|test|start]")
        return
    
    command = sys.argv[1].lower()
    
    if command == "setup":
        run_setup()
    elif command == "install":
        install_dependencies()
    elif command == "test":
        run_tests()
    elif command == "start":
        start_server()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: setup, install, test, start")

if __name__ == "__main__":
    main()