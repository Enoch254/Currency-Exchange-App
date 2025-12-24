$ErrorActionPreference = "Stop"
$toolsDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App\tools"
$flutterUrl = "https://storage.googleapis.com/flutter_infra_release/releases/stable/windows/flutter_windows_3.24.3-stable.zip"
$zipPath = "$toolsDir\flutter.zip"
$destPath = "$toolsDir"

if (-Not (Test-Path $toolsDir)) { New-Item -ItemType Directory -Force -Path $toolsDir }

Write-Host "Downloading Flutter (using BITS)..."
Start-BitsTransfer -Source $flutterUrl -Destination $zipPath -Priority Foreground

Write-Host "Extracting Flutter..."
Expand-Archive -Path $zipPath -DestinationPath $destPath -Force

Write-Host "Flutter setup check..."
$flutterBin = "$destPath\flutter\bin"
if (Test-Path $flutterBin) {
    Write-Host "Flutter extracted successfully to $flutterBin"
}
else {
    Write-Error "Flutter extraction failed."
}
