$ErrorActionPreference = "Stop"
$baseDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App"
$toolsDir = "$baseDir\tools"

# Paths
$flutterBin = "$toolsDir\flutter\bin"
$javaHome = "$toolsDir\java\jdk-17.0.10+7" # Adjust if folder structure differs inside zip
# Check actual java path
if (-Not (Test-Path "$javaHome")) {
    $javaFiles = Get-ChildItem -Path "$toolsDir\java" -Directory
    if ($javaFiles.Count -gt 0) {
        $javaHome = $javaFiles[0].FullName
    }
}
$javaBin = "$javaHome\bin"
$androidSdk = "$toolsDir\android_sdk"

# Environment Variables
$env:JAVA_HOME = $javaHome
$env:ANDROID_HOME = $androidSdk
$env:ANDROID_SDK_ROOT = $androidSdk
$env:Path = "$flutterBin;$javaBin;" + $env:Path

Write-Host "Environment Configured:"
Write-Host "JAVA_HOME: $env:JAVA_HOME"
Write-Host "ANDROID_HOME: $env:ANDROID_HOME"
Write-Host "Flutter: $flutterBin"

# Verify
Write-Host "`nRunning Flutter Doctor..."
& flutter doctor -v

# Build
# Write-Host "`nBuilding APK..."
# & flet build apk --verbose
