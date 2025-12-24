$ErrorActionPreference = "Stop"
$baseDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App"
$toolsDir = "$baseDir\tools"

# Java Setup
$javaHome = "$toolsDir\java\jdk-17.0.10+7"
if (-Not (Test-Path "$javaHome")) {
    $javaFiles = Get-ChildItem -Path "$toolsDir\java" -Directory
    if ($javaFiles.Count -gt 0) { $javaHome = $javaFiles[0].FullName }
}
$env:JAVA_HOME = $javaHome
$env:Path = "$javaHome\bin;" + $env:Path

# Android SDK Setup
$androidSdk = "$toolsDir\android_sdk"
$sdkManager = "$androidSdk\cmdline-tools\latest\bin\sdkmanager.bat"

Write-Host "Installing Android SDK Components..."
# accept licenses automatically with yes |
echo "y" | & $sdkManager "platform-tools" "platforms;android-34" "build-tools;34.0.0"

Write-Host "Done."
