#!/usr/bin/env python3
"""
██████╗  █████╗ ██████╗ ██╗  ██╗███╗   ██╗███████╗████████╗
██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝████╗  ██║██╔════╝╚══██╔══╝
██║  ██║███████║██████╔╝█████╔╝ ██╔██╗ ██║███████╗   ██║   
██║  ██║██╔══██║██╔══██╗██╔═██╗ ██║╚██╗██║╚════██║   ██║   
██████╔╝██║  ██║██║  ██║██║  ██╗██║ ╚████║███████║   ██║   
╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ╚═══╝  

        ███████╗███████╗ ██████╗██║   ██╗██████╗ ███████╗
        ██╔════╝██╔════╝██╔════╝██║   ██║██╔══██╗██╔════╝
        ███████╗█████╗  ██║     ██║   ██║██████╔╝█████╗  
        ╚════██║██╔══╝  ██║     ██║   ██║██╔══██╗██╔══╝  
        ███████║███████╗╚██████╗╚██████╔╝██║  ██║███████╗
        ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝

        AUTO IP CHANGER v4.0 PRO
        Custom interval setting
        Created by: darknetsecure77
        YouTube: @darknetsecure77
"""

import os
import sys
import time
import random
import subprocess
import requests
from datetime import datetime

# Color codes
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# Global variables
running = True
change_count = 0
start_time = None
change_interval = 15  # Default 15 seconds

def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Print hacker-style banner"""
    clear_screen()
    print(f"""{Colors.CYAN}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║    ██████╗  █████╗ ██████╗ ██╗  ██╗███╗   ██╗███████╗   ║
║    ██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝████╗  ██║██╔════╝   ║
║    ██║  ██║███████║██████╔╝█████╔╝ ██╔██╗ ██║███████╗   ║
║    ██║  ██║██╔══██║██╔══██╗██╔═██╗ ██║╚██╗██║╚════██║   ║
║    ██████╔╝██║  ██║██║  ██║██║  ██╗██║ ╚████║███████╗   ║
║    ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ║
║                                                          ║
║        ███████╗███████╗ ██████╗██║   ██╗██████╗ ███████╗║
║        ██╔════╝██╔════╝██╔════╝██║   ██║██╔══██╗██╔════╝║
║        ███████╗█████╗  ██║     ██║   ██║██████╔╝█████╗  ║
║        ╚════██║██╔══╝  ██║     ██║   ██║██╔══██╗██╔══╝  ║
║        ███████║███████╗╚██████╗╚██████╔╝██║  ██║███████╗║
║        ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝║
║                                                          ║
╚══════════════════════════════════════════════════════════╝

{Colors.GREEN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║           AUTO IP CHANGER v4.0 PRO                       ║
║           ──────────────────────────                     ║
║           Custom Interval Settings                       ║
║                                                          ║
║           Created by: darknetsecure77                    ║
║           YouTube: @darknetsecure77                      ║
║           Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}               ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝{Colors.END}
""")

def check_root():
    """Check if running as root"""
    if os.geteuid() != 0:
        print(f"\n{Colors.RED}{Colors.BOLD}[!] ERROR: Run as root!{Colors.END}")
        print(f"{Colors.YELLOW}[*] Use: sudo python3 {sys.argv[0]}{Colors.END}")
        sys.exit(1)

def install_tor():
    """Install Tor if not present"""
    print(f"\n{Colors.CYAN}[*] Checking Tor installation...{Colors.END}")
    
    try:
        result = subprocess.run(['which', 'tor'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"{Colors.GREEN}[✓] Tor is already installed{Colors.END}")
            return True
    except:
        pass
    
    print(f"{Colors.YELLOW}[*] Installing Tor...{Colors.END}")
    
    try:
        if os.path.exists('/etc/debian_version'):
            os.system('apt-get update && apt-get install -y tor')
        elif os.path.exists('/etc/redhat-release'):
            os.system('yum install -y tor')
        elif os.path.exists('/etc/arch-release'):
            os.system('pacman -S --noconfirm tor')
        else:
            print(f"{Colors.RED}[!] Could not detect OS{Colors.END}")
            return False
        
        print(f"{Colors.GREEN}[✓] Tor installed successfully{Colors.END}")
        return True
    except Exception as e:
        print(f"{Colors.RED}[!] Failed to install Tor: {e}{Colors.END}")
        return False

def start_tor():
    """Start Tor service"""
    print(f"{Colors.CYAN}[*] Starting Tor service...{Colors.END}")
    
    try:
        subprocess.run(['pkill', 'tor'], capture_output=True)
        time.sleep(1)
        
        subprocess.Popen(['tor'], 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        
        print(f"{Colors.GREEN}[✓] Tor started{Colors.END}")
        time.sleep(5)
        return True
    except Exception as e:
        print(f"{Colors.RED}[!] Failed to start Tor: {e}{Colors.END}")
        return False

def get_ip():
    """Get current public IP"""
    try:
        services = [
            'https://api.ipify.org',
            'https://icanhazip.com',
            'https://checkip.amazonaws.com'
        ]
        
        for service in services:
            try:
                response = requests.get(service, timeout=5)
                if response.status_code == 200:
                    return response.text.strip()
            except:
                continue
        
        return "Unknown"
    except:
        return "Error"

def change_ip():
    """Change IP address"""
    global change_count
    
    try:
        import socket
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect(('127.0.0.1', 9051))
            s.send(b'AUTHENTICATE ""\r\n')
            response = s.recv(1024)
            
            if b'250' in response:
                s.send(b'SIGNAL NEWNYM\r\n')
                response = s.recv(1024)
            s.close()
        except:
            subprocess.run(['pkill', '-HUP', 'tor'], capture_output=True)
        
        time.sleep(2)
        
        new_ip = get_ip()
        change_count += 1
        
        return new_ip
    except Exception as e:
        print(f"{Colors.RED}[!] Error changing IP: {e}{Colors.END}")
        return None

def show_stats():
    """Show statistics"""
    global change_count, start_time, change_interval
    
    elapsed = time.time() - start_time if start_time else 0
    hours = int(elapsed // 3600)
    minutes = int((elapsed % 3600) // 60)
    seconds = int(elapsed % 60)
    
    print(f"{Colors.CYAN}{'═'*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}AUTO IP CHANGER - RUNNING{Colors.END}")
    print(f"{Colors.CYAN}{'─'*70}{Colors.END}")
    print(f"{Colors.YELLOW}IP Changes: {change_count:6d} | Interval: {change_interval}s")
    print(f"{Colors.MAGENTA}Run Time: {hours:02d}:{minutes:02d}:{seconds:02d}")
    print(f"{Colors.CYAN}{'─'*70}{Colors.END}")

def get_interval_settings():
    """Get interval settings from user"""
    global change_interval
    
    print(f"\n{Colors.GREEN}{'═'*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}INTERVAL SETTINGS{Colors.END}")
    print(f"{Colors.GREEN}{'═'*70}{Colors.END}")
    
    print(f"\n{Colors.YELLOW}Select interval mode:{Colors.END}")
    print(f"{Colors.GREEN}[1]{Colors.END} Fixed interval (same time every change)")
    print(f"{Colors.GREEN}[2]{Colors.END} Random interval (range of seconds)")
    print(f"{Colors.GREEN}[3]{Colors.END} Use default (15 seconds)")
    
    mode = input(f"\n{Colors.WHITE}Select mode (1-3): {Colors.END}").strip()
    
    if mode == '1':
        try:
            interval = int(input(f"{Colors.WHITE}Enter interval in seconds (1-300): {Colors.END}"))
            if 1 <= interval <= 300:
                change_interval = interval
                print(f"{Colors.GREEN}[✓] Set to {interval} seconds{Colors.END}")
            else:
                print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
                change_interval = 15
        except:
            print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
            change_interval = 15
    
    elif mode == '2':
        try:
            min_time = int(input(f"{Colors.WHITE}Enter minimum seconds (1-300): {Colors.END}"))
            max_time = int(input(f"{Colors.WHITE}Enter maximum seconds ({min_time+1}-600): {Colors.END}"))
            
            if 1 <= min_time < max_time <= 600:
                # Store as tuple for random mode
                change_interval = (min_time, max_time)
                print(f"{Colors.GREEN}[✓] Set to random {min_time}-{max_time} seconds{Colors.END}")
            else:
                print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
                change_interval = 15
        except:
            print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
            change_interval = 15
    
    elif mode == '3':
        change_interval = 15
        print(f"{Colors.GREEN}[✓] Using default 15 seconds{Colors.END}")
    
    else:
        print(f"{Colors.YELLOW}[!] Invalid choice. Using 15 seconds{Colors.END}")
        change_interval = 15
    
    time.sleep(2)

def auto_ip_changer():
    """Main automatic IP changer with custom interval"""
    global change_count, start_time, running, change_interval
    
    start_time = time.time()
    
    print(f"\n{Colors.GREEN}{'═'*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.MAGENTA}AUTO MODE ACTIVATED{Colors.END}")
    
    if isinstance(change_interval, tuple):
        print(f"{Colors.YELLOW}IP will change randomly every {change_interval[0]}-{change_interval[1]} seconds{Colors.END}")
    else:
        print(f"{Colors.YELLOW}IP will change every {change_interval} seconds{Colors.END}")
    
    print(f"{Colors.RED}Press Ctrl+C to stop{Colors.END}")
    print(f"{Colors.GREEN}{'═'*70}{Colors.END}\n")
    
    try:
        while running:
            clear_screen()
            print_banner()
            show_stats()
            
            old_ip = get_ip()
            print(f"\n{Colors.CYAN}[*] Current IP: {old_ip}{Colors.END}")
            
            print(f"{Colors.YELLOW}[*] Changing IP...{Colors.END}")
            new_ip = change_ip()
            
            if new_ip and new_ip != "Unknown" and new_ip != "Error":
                print(f"{Colors.GREEN}[✓] New IP: {new_ip}{Colors.END}")
                
                try:
                    response = requests.get(f'https://ipapi.co/{new_ip}/json/', timeout=3)
                    if response.status_code == 200:
                        data = response.json()
                        city = data.get('city', 'Unknown')
                        country = data.get('country_name', 'Unknown')
                        print(f"{Colors.BLUE}[*] Location: {city}, {country}{Colors.END}")
                except:
                    pass
            else:
                print(f"{Colors.RED}[!] Failed to get new IP{Colors.END}")
            
            # Calculate next interval
            if isinstance(change_interval, tuple):
                next_interval = random.randint(change_interval[0], change_interval[1])
            else:
                next_interval = change_interval
            
            print(f"\n{Colors.MAGENTA}[*] Next IP change in {next_interval} seconds{Colors.END}")
            
            # Countdown with live update
            for remaining in range(next_interval, 0, -1):
                if not running:
                    break
                
                # Update display every second
                clear_screen()
                print_banner()
                show_stats()
                
                print(f"\n{Colors.CYAN}[*] Current IP: {new_ip if new_ip else old_ip}{Colors.END}")
                print(f"\n{Colors.YELLOW}{'═'*50}{Colors.END}")
                print(f"{Colors.GREEN}[✓] Last IP change: #{change_count}")
                
                # Show progress bar
                progress = int((next_interval - remaining) / next_interval * 50)
                bar = "█" * progress + "░" * (50 - progress)
                print(f"{Colors.CYAN}[{bar}]")
                
                print(f"{Colors.MAGENTA}[*] Next change in: {remaining:3d} seconds")
                print(f"{Colors.YELLOW}{'═'*50}{Colors.END}")
                
                time.sleep(1)
    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[*] Stopping auto IP changer...{Colors.END}")
        running = False

def manual_mode():
    """Manual control mode"""
    global change_count
    
    while True:
        clear_screen()
        print_banner()
        
        print(f"\n{Colors.GREEN}{'═'*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.CYAN}MANUAL CONTROL PANEL{Colors.END}")
        print(f"{Colors.GREEN}{'═'*70}{Colors.END}")
        
        print(f"\n{Colors.YELLOW}[1]{Colors.END} Change IP Now")
        print(f"{Colors.YELLOW}[2]{Colors.END} Check Current IP")
        print(f"{Colors.YELLOW}[3]{Colors.END} Start Auto Mode")
        print(f"{Colors.YELLOW}[4]{Colors.END} Set Interval")
        print(f"{Colors.YELLOW}[5]{Colors.END} Exit")
        
        choice = input(f"\n{Colors.WHITE}Select: {Colors.END}").strip()
        
        if choice == '1':
            print(f"\n{Colors.CYAN}[*] Changing IP...{Colors.END}")
            new_ip = change_ip()
            if new_ip:
                print(f"{Colors.GREEN}[✓] New IP: {new_ip}{Colors.END}")
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.END}")
        
        elif choice == '2':
            ip = get_ip()
            print(f"\n{Colors.GREEN}[*] Current IP: {ip}{Colors.END}")
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.END}")
        
        elif choice == '3':
            auto_ip_changer()
        
        elif choice == '4':
            get_interval_settings()
        
        elif choice == '5':
            print(f"\n{Colors.GREEN}[*] Thank you for using DARKNET SECURE 77!{Colors.END}")
            sys.exit(0)

def quick_start():
    """Quick start with minimal input"""
    global change_interval
    
    print(f"\n{Colors.GREEN}{'═'*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.MAGENTA}QUICK START MODE{Colors.END}")
    print(f"{Colors.GREEN}{'═'*70}{Colors.END}")
    
    print(f"\n{Colors.YELLOW}How often should IP change?{Colors.END}")
    print(f"{Colors.GREEN}[1]{Colors.END} Fast (5 seconds)")
    print(f"{Colors.GREEN}[2]{Colors.END} Medium (15 seconds) - Recommended")
    print(f"{Colors.GREEN}[3]{Colors.END} Slow (30 seconds)")
    print(f"{Colors.GREEN}[4]{Colors.END} Custom (Enter seconds)")
    
    choice = input(f"\n{Colors.WHITE}Select (1-4): {Colors.END}").strip()
    
    if choice == '1':
        change_interval = 5
        print(f"{Colors.GREEN}[✓] Set to 5 seconds{Colors.END}")
    elif choice == '2':
        change_interval = 15
        print(f"{Colors.GREEN}[✓] Set to 15 seconds{Colors.END}")
    elif choice == '3':
        change_interval = 30
        print(f"{Colors.GREEN}[✓] Set to 30 seconds{Colors.END}")
    elif choice == '4':
        try:
            custom = int(input(f"{Colors.WHITE}Enter seconds (1-300): {Colors.END}"))
            if 1 <= custom <= 300:
                change_interval = custom
                print(f"{Colors.GREEN}[✓] Set to {custom} seconds{Colors.END}")
            else:
                print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
                change_interval = 15
        except:
            print(f"{Colors.RED}[!] Invalid. Using 15 seconds{Colors.END}")
            change_interval = 15
    else:
        print(f"{Colors.YELLOW}[!] Using default 15 seconds{Colors.END}")
        change_interval = 15
    
    time.sleep(2)
    auto_ip_changer()

def main():
    """Main function"""
    global running
    
    try:
        print_banner()
        check_root()
        
        if install_tor():
            start_tor()
        else:
            print(f"{Colors.YELLOW}[!] Continuing without Tor...{Colors.END}")
        
        print(f"\n{Colors.GREEN}{'═'*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.MAGENTA}MAIN MENU{Colors.END}")
        print(f"{Colors.GREEN}{'═'*70}{Colors.END}")
        
        print(f"\n{Colors.YELLOW}[1]{Colors.END} Quick Start (Recommended)")
        print(f"{Colors.YELLOW}[2]{Colors.END} Manual Control")
        print(f"{Colors.YELLOW}[3]{Colors.END} Advanced Settings")
        print(f"{Colors.YELLOW}[4]{Colors.END} Exit")
        
        choice = input(f"\n{Colors.WHITE}Select (1-4): {Colors.END}").strip()
        
        if choice == '1':
            quick_start()
        elif choice == '2':
            manual_mode()
        elif choice == '3':
            get_interval_settings()
            auto_ip_changer()
        elif choice == '4':
            print(f"\n{Colors.GREEN}[*] Goodbye!{Colors.END}")
            sys.exit(0)
        else:
            print(f"{Colors.RED}[!] Invalid. Starting quick mode...{Colors.END}")
            time.sleep(2)
            quick_start()
    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[*] Stopped by user{Colors.END}")
        running = False
    except Exception as e:
        print(f"\n{Colors.RED}[!] Error: {e}{Colors.END}")

if __name__ == "__main__":
    main()

