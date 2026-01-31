import os
import sys
from pathlib import Path

def setup_project():
    """Setup the Agentic Honey-Pot project structure"""
    
    # Create project directory if it doesn't exist
    project_dir = Path(".")
    
    # Create necessary directories
    dirs_to_create = [
        "logs",
        "data",
        "config"
    ]
    
    for dir_name in dirs_to_create:
        dir_path = project_dir / dir_name
        dir_path.mkdir(exist_ok=True)
        print(f"Created directory: {dir_path}")
    
    # Create a sample config file if it doesn't exist
    config_file = project_dir / "config" / "settings.json"
    if not config_file.exists():
        config_data = {
            "api_key": "your-secret-api-key-here",
            "guvi_callback_url": "https://hackathon.guvi.in/api/updateHoneyPotFinalResult",
            "debug": True,
            "port": 5000,
            "scam_keywords": [
                "bank account", "blocked", "verify", "urgent", "immediately", 
                "UPI", "transfer", "payment", "suspension", "security code",
                "verification", "confirm", "PIN", "password", "login"
            ]
        }
        
        with open(config_file, 'w') as f:
            import json
            json.dump(config_data, f, indent=2)
        
        print(f"Created config file: {config_file}")
    
    print("Project setup completed!")

if __name__ == "__main__":
    setup_project()