Add-Type -AssemblyName System.Drawing

$srcPath = Resolve-Path "public/icon-512.png"
$src = [System.Drawing.Bitmap]::FromFile($srcPath)

function Resize-Image($source, $width, $height) {
    $dest = New-Object System.Drawing.Bitmap $width, $height
    $graphics = [System.Drawing.Graphics]::FromImage($dest)
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $graphics.Clear([System.Drawing.Color]::Transparent)
    $graphics.DrawImage($source, 0, 0, $width, $height)
    $graphics.Dispose()
    return $dest
}

function Create-Foreground($source, $canvasSize, $logoSize) {
    $dest = New-Object System.Drawing.Bitmap $canvasSize, $canvasSize
    $graphics = [System.Drawing.Graphics]::FromImage($dest)
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $graphics.Clear([System.Drawing.Color]::Transparent)
    $offset = [int](($canvasSize - $logoSize) / 2)
    $graphics.DrawImage($source, $offset, $offset, $logoSize, $logoSize)
    $graphics.Dispose()
    return $dest
}

function Create-Splash($source, $width, $height, $logoSize) {
    $dest = New-Object System.Drawing.Bitmap $width, $height
    $graphics = [System.Drawing.Graphics]::FromImage($dest)
    $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $bg = [System.Drawing.ColorTranslator]::FromHtml("#0a0a0f")
    $graphics.Clear($bg)
    $offsetX = [int](($width - $logoSize) / 2)
    $offsetY = [int](($height - $logoSize) / 2)
    $graphics.DrawImage($source, $offsetX, $offsetY, $logoSize, $logoSize)
    $graphics.Dispose()
    return $dest
}

# 1. Launcher Mipmaps
$densities = @(
    @{ Name = "mdpi"; Size = 48; FgCanvas = 108; FgLogo = 72 },
    @{ Name = "hdpi"; Size = 72; FgCanvas = 162; FgLogo = 108 },
    @{ Name = "xhdpi"; Size = 96; FgCanvas = 216; FgLogo = 144 },
    @{ Name = "xxhdpi"; Size = 144; FgCanvas = 324; FgLogo = 216 },
    @{ Name = "xxxhdpi"; Size = 192; FgCanvas = 432; FgLogo = 288 }
)

foreach ($d in $densities) {
    $dir = "android/app/src/main/res/mipmap-$($d.Name)"
    if (!(Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force }

    $icon = Resize-Image $src $d.Size $d.Size
    $icon.Save("$dir/ic_launcher.png", [System.Drawing.Imaging.ImageFormat]::Png)
    $icon.Save("$dir/ic_launcher_round.png", [System.Drawing.Imaging.ImageFormat]::Png)
    $icon.Dispose()

    $fg = Create-Foreground $src $d.FgCanvas $d.FgLogo
    $fg.Save("$dir/ic_launcher_foreground.png", [System.Drawing.Imaging.ImageFormat]::Png)
    $fg.Dispose()
    Write-Host "Updated icons for mipmap-$($d.Name)"
}

# 2. Splash Screens
$splashes = @(
    @{ Dir = "android/app/src/main/res/drawable"; W = 480; H = 800; Logo = 220 },
    @{ Dir = "android/app/src/main/res/drawable-port-mdpi"; W = 320; H = 480; Logo = 150 },
    @{ Dir = "android/app/src/main/res/drawable-port-hdpi"; W = 480; H = 800; Logo = 220 },
    @{ Dir = "android/app/src/main/res/drawable-port-xhdpi"; W = 720; H = 1280; Logo = 320 },
    @{ Dir = "android/app/src/main/res/drawable-port-xxhdpi"; W = 960; H = 1600; Logo = 420 },
    @{ Dir = "android/app/src/main/res/drawable-port-xxxhdpi"; W = 1280; H = 1920; Logo = 540 },
    @{ Dir = "android/app/src/main/res/drawable-land-mdpi"; W = 480; H = 320; Logo = 150 },
    @{ Dir = "android/app/src/main/res/drawable-land-hdpi"; W = 800; H = 480; Logo = 220 },
    @{ Dir = "android/app/src/main/res/drawable-land-xhdpi"; W = 1280; H = 720; Logo = 320 },
    @{ Dir = "android/app/src/main/res/drawable-land-xxhdpi"; W = 1600; H = 960; Logo = 420 },
    @{ Dir = "android/app/src/main/res/drawable-land-xxxhdpi"; W = 1920; H = 1280; Logo = 540 }
)

foreach ($s in $splashes) {
    if (!(Test-Path $s.Dir)) { New-Item -ItemType Directory -Path $s.Dir -Force }
    $splash = Create-Splash $src $s.W $s.H $s.Logo
    $splash.Save("$($s.Dir)/splash.png", [System.Drawing.Imaging.ImageFormat]::Png)
    $splash.Dispose()
    Write-Host "Updated splash for $($s.Dir)"
}

$src.Dispose()
Write-Host "All icons and splash screens successfully replaced with StoiCom branding!"
