# Genera el Android App Bundle (AAB) firmado para subir a Google Play.
#
# Uso (desde la raíz del repo):
#   .\scripts\android-release.ps1                  # mismo versionCode
#   .\scripts\android-release.ps1 -Bump            # sube versionCode en 1 (cada subida a Play lo exige)
#
# Primera vez: crea la llave de firma con .\scripts\android-keystore.ps1
# Salida: android\app\build\outputs\bundle\release\app-release.aab

param([switch]$Bump)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$android = Join-Path $root 'android'
$props = Join-Path $android 'keystore.properties'
$gradleFile = Join-Path $android 'app\build.gradle'

# Capacitor 8 compila con Java 21. Una terminal abierta antes de instalar el
# JDK conserva el JAVA_HOME viejo: se busca el 21 y se usa en este proceso.
$jdk21 = Get-ChildItem 'C:\Program Files\Eclipse Adoptium' -Directory -Filter 'jdk-21*' -ErrorAction SilentlyContinue |
    Sort-Object Name -Descending | Select-Object -First 1
if ($jdk21) {
    $env:JAVA_HOME = $jdk21.FullName
    $env:Path = "$($jdk21.FullName)\bin;$env:Path"
} elseif (-not ($env:JAVA_HOME -like '*21*')) {
    Write-Error 'No encontré JDK 21. Instálalo: winget install EclipseAdoptium.Temurin.21.JDK'
}
Write-Host "Java: $env:JAVA_HOME"

if (-not (Test-Path $props)) {
    Write-Error "Falta android\keystore.properties. Ejecuta primero .\scripts\android-keystore.ps1"
}

if ($Bump) {
    $content = Get-Content $gradleFile -Raw
    $current = [int]([regex]::Match($content, 'versionCode (\d+)').Groups[1].Value)
    $next = $current + 1
    $content = $content -replace "versionCode $current", "versionCode $next"
    [System.IO.File]::WriteAllText($gradleFile, $content)
    Write-Host "versionCode: $current -> $next"
}

Push-Location $root
try {
    npx cap sync android
    if ($LASTEXITCODE -ne 0) { throw 'cap sync falló' }
} finally { Pop-Location }

Push-Location $android
try {
    .\gradlew.bat bundleRelease
    if ($LASTEXITCODE -ne 0) { throw 'bundleRelease falló' }
} finally { Pop-Location }

$aab = Join-Path $android 'app\build\outputs\bundle\release\app-release.aab'
Write-Host ""
Write-Host "Listo: $aab" -ForegroundColor Green
Write-Host "Súbelo en Play Console -> Pruebas -> Prueba cerrada -> Crear versión."
