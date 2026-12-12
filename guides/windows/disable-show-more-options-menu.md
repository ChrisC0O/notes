# Disable the "Show more options" Menu (Windows 11)

Restore the classic full right-click context menu in Windows 11 instead of the trimmed-down one.

### Option 1: Manual Method

1. **Right-click the Start button** and choose **Windows Terminal** (or **Windows PowerShell**).

2. **Copy the commands below**, paste them into the Windows Terminal window, and press **Enter**:

   ```bash
   reg.exe add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve
   reg.exe add "HKCU\Software\Classes\CLSID\{51668040-5e31-4023-bbe3-149163bd80f1}\InprocServer32" /f /ve
   ```
