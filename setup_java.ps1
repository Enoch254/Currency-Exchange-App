$ErrorActionPreference = "Stop"
$toolsDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App\tools"
$javaUrl = "https://github.com/adoptium/temurin17-binaries/releases/download/jdk-17.0.10%2B7/OpenJDK17U-jdk_x64_windows_hotspot_17.0.10_7.zip"
$zipPath = "$toolsDir\java.zip"
$destPath = "$toolsDir\java"

if (-Not (Test-Path $toolsDir)) { New-Item -ItemType Directory -Force -Path $toolsDir }

Write-Host "Downloading Java (using BITS)..."
Start-BitsTransfer -Source $javaUrl -Destination $zipPath -Priority Foreground

Write-Host "Extracting Java..."
Expand-Archive -Path $zipPath -DestinationPath $destPath -Force

Write-Host "Java setup complete."
