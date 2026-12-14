# Unlock No 1

**Unlock No 1** is a Python-based Android Utility & Repair Tool built with `customtkinter`. It provides an easy-to-use graphical interface for common Android servicing, debugging, flashing, and unlocking operations across multiple protocols and chipsets.

## Features

- **ADB (Android Debug Bridge)**
  - Check connected ADB devices (`adb devices`)
  - Read device information (Model, Android Version, Serial)
  - Reboot to System, Recovery, or Bootloader
  - Remove screen lock (rooted devices only)
- **Fastboot**
  - Check connected Fastboot devices (`fastboot devices`)
  - Read device variables (`fastboot getvar all`)
  - Unlock / Lock bootloader
  - Format `userdata` & `cache`
  - Reboot device
- **MediaTek (MTK)**
  - Integration with `mtkclient` (`mtk`) for MediaTek devices
  - Read device info, backup `boot` & `vbmeta`, erase FRP, and unlock bootloader
- **Samsung (Odin / ADB)** & **Qualcomm (EDL 9008)** *(extended support)*

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rajdeep670/Unlock-No-1.git
   cd Unlock-No-1
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up platform tools:**
   - Download Android SDK Platform-Tools.
   - Place `adb.exe` and `fastboot.exe` (along with their required `.dll` files on Windows) inside the `tools/` directory in the project root.

4. **Run the application:**
   ```bash
   python unlock_no_1.py
   ```

## Disclaimer

> **For Educational & Authorized Servicing Use Only**
>
> This tool is intended strictly for educational purposes, personal device recovery, and authorized repair by device owners or certified technicians. Modifying system partitions, unlocking bootloaders, or bypassing security features on devices you do not own or do not have explicit permission to service may violate local laws and void device warranties. The author assumes no responsibility or liability for any data loss, bricked devices, or misuse of this software.
