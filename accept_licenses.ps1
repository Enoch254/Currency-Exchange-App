$ErrorActionPreference = "Stop"
$baseDir = "c:\Users\Enoch Omari\Documents\Enoch Cyber Security Projects\Currency-Exchange-App"
$toolsDir = "$baseDir\tools"

# Env Setup
$javaHome = "$toolsDir\java\jdk-17.0.10+7"
if (-Not (Test-Path "$javaHome")) {
    $javaFiles = Get-ChildItem -Path "$toolsDir\java" -Directory
    if ($javaFiles.Count -gt 0) { $javaHome = $javaFiles[0].FullName }
}
$env:JAVA_HOME = $javaHome
$androidSdk = "$toolsDir\android_sdk"
$env:ANDROID_HOME = $androidSdk
$env:ANDROID_SDK_ROOT = $androidSdk
$flutterBin = "$toolsDir\flutter\bin"
$env:Path = "$flutterBin;$javaHome\bin;" + $env:Path

Write-Host "Accepting Android Licenses..."
$y = 1..7 | % { "y" }
$y | & "$flutterBin\flutter.bat" doctor --android-licenses
Write-Host "Done."
