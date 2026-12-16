I'll check the current state of NVIDIA packaging in Debian 13 before giving you commands, since trixie changed a few things.

Your card is an RTX 3080 Ti (Ampere), which Debian 13's packaged driver supports fine — trixie ships nvidia-driver 550.163.01-2 in non-free. The flickering is very likely nouveau's DisplayPort/reclocking behaviour at 3440x1440, so the proprietary driver should clear it up.

Run these over SSH, one block at a time.

**1. Check your repo components**

```bash
cat /etc/apt/sources.list 2>/dev/null; cat /etc/apt/sources.list.d/*.sources 2>/dev/null
```

The driver is in `non-free`, which a stock install leaves out. If you see only `main` (or `main non-free-firmware`), add the rest. Trixie's installer normally writes the newer deb822 format:

```bash
# deb822 format (/etc/apt/sources.list.d/debian.sources)
sudo sed -i 's/^Components: .*/Components: main contrib non-free non-free-firmware/' /etc/apt/sources.list.d/debian.sources
```

If instead your lines live in the old `/etc/apt/sources.list` style, use this one:

```bash
sudo sed -i -E 's/^(deb(-src)? .*) main.*$/\1 main contrib non-free non-free-firmware/' /etc/apt/sources.list
```

**2. Update and confirm the card is detected**

```bash
sudo apt update
sudo apt install -y linux-headers-amd64 nvidia-detect
nvidia-detect
```

`nvidia-detect` should name `nvidia-driver` for your GA102. `linux-headers-amd64` is the tracking metapackage, so future kernel upgrades pull matching headers and DKMS keeps rebuilding.

**3. Check Secure Boot before you install**

```bash
mokutil --sb-state
```

This matters a lot in your situation. The package blacklists nouveau, so if Secure Boot is enabled and the DKMS module is unsigned, you reboot into *no* display at all rather than a flickering one. If it says `SecureBoot enabled`, tell me and we'll handle MOK enrolment (which needs physical keyboard access at boot) before going further.

**4. Install the driver**

```bash
sudo apt install -y nvidia-driver firmware-misc-nonfree
```

This pulls in `nvidia-kernel-dkms` and builds the module against 6.12.117. Watch the output for DKMS build errors — don't reboot if the build fails.

**5. Verify the module built, then reboot**

```bash
dkms status
sudo reboot
```

**6. After it comes back up**

```bash
nvidia-smi
lsmod | grep -E 'nvidia|nouveau'
```

`nvidia-smi` should print your 3080 Ti and driver 550.163.01, and `nouveau` should be absent from `lsmod`.

If the screen is black after the reboot, you'll still have SSH — send me `sudo dmesg | grep -i -E 'nvidia|nouveau|drm'` and `cat /var/log/Xorg.0.log | grep -i -E 'EE|nvidia'` and we'll go from there.

One note: if the flickering persists even on the proprietary driver, it's worth suspecting the DisplayPort cable itself — 3440x1440 pushes enough bandwidth that a marginal cable intermittently drops the link. But get the driver on first.

Sources:
- [Debian Wiki — NvidiaGraphicsDrivers](https://wiki.debian.org/NvidiaGraphicsDrivers)
- [packages.debian.org — nvidia-driver (trixie)](https://packages.debian.org/trixie/nvidia-driver)
