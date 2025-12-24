$ErrorActionPreference = "Stop"
$toolsDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App\tools"
$sdkUrl = "https://dl.google.com/android/repository/commandlinetools-win-10406996_latest.zip"
$zipPath = "$toolsDir\android_cmdline.zip"
$destPath = "$toolsDir\android_sdk"

if (-Not (Test-Path $toolsDir)) { New-Item -ItemType Directory -Force -Path $toolsDir }

Write-Host "Downloading Android Command Line Tools (using BITS)..."
Start-BitsTransfer -Source $sdkUrl -Destination $zipPath -Priority Foreground

Write-Host "Extracting Android SDK..."
Expand-Archive -Path $zipPath -DestinationPath $destPath -Force

# restructure
$cmdlineDir = "$destPath\cmdline-tools"
$latestDir = "$cmdlineDir\latest"
if (-Not (Test-Path $latestDir)) {
    New-Item -ItemType Directory -Force -Path $latestDir
    Move-Item -Path "$cmdlineDir\bin", "$cmdlineDir\lib", "$cmdlineDir\NOTICE.txt", "$cmdlineDir\source.properties" -Destination $latestDir
}

Write-Host "Android SDK setup complete."
