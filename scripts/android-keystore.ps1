# Crea la llave de firma de StoiCom (una sola vez) y android\keystore.properties.
#
# keytool te pedirá la contraseña y tus datos: la contraseña la eliges tú y
# no se guarda en git (*.jks y keystore.properties están en .gitignore).
#
# IMPORTANTE: guarda una copia de android\stoicom-release.jks y de la
# contraseña fuera de este PC (gestor de contraseñas). Con Play App Signing
# esta es tu "upload key": si la pierdes, se puede reemplazar desde Play
# Console, pero es un trámite.

$ErrorActionPreference = 'Stop'
$android = Join-Path (Split-Path -Parent $PSScriptRoot) 'android'
$jks = Join-Path $android 'stoicom-release.jks'
$props = Join-Path $android 'keystore.properties'

if (Test-Path $jks) {
    Write-Error "Ya existe $jks. No la sobrescribo: perderías la llave con la que firmas."
}

keytool -genkeypair -v -keystore $jks -alias stoicom -keyalg RSA -keysize 2048 -validity 10000
if ($LASTEXITCODE -ne 0) { throw 'keytool falló' }

$secure = Read-Host 'Escribe otra vez la contraseña del keystore (para keystore.properties)' -AsSecureString
$plain = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure))

@"
storeFile=stoicom-release.jks
storePassword=$plain
keyAlias=stoicom
keyPassword=$plain
"@ | Set-Content -Path $props -Encoding ascii

Write-Host "Creado $props (ignorado por git)." -ForegroundColor Green
Write-Host "Ahora: .\scripts\android-release.ps1"
