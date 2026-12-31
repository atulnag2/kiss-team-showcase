# Reconstruct KISS Team Showcase v0.3.8 ZIP from the public GitHub release segments.
$ErrorActionPreference = "Stop"

$baseUrl = "https://raw.githubusercontent.com/atulnag2/kiss-team-showcase/main/releases"
$parts = @(
    "kiss-team-showcase-0.3.8.zip.b64.part01",
    "kiss-team-showcase-0.3.8.zip.b64.part02",
    "kiss-team-showcase-0.3.8.zip.b64.part02a",
    "kiss-team-showcase-0.3.8.zip.b64.part03",
    "kiss-team-showcase-0.3.8.zip.b64.part02b",
    "kiss-team-showcase-0.3.8.zip.b64.part04",
    "kiss-team-showcase-0.3.8.zip.b64.part04b",
    "kiss-team-showcase-0.3.8.zip.b64.part05",
    "kiss-team-showcase-0.3.8.zip.b64.part05b",
    "kiss-team-showcase-0.3.8.zip.b64.part06",
    "kiss-team-showcase-0.3.8.zip.b64.part06b"
)

$outputDir = Split-Path -Parent $PSScriptRoot
$tempDir = Join-Path $outputDir ".kiss-team-showcase-release"
New-Item -ItemType Directory -Force -Path $tempDir | Out-Null

$builder = New-Object System.Text.StringBuilder
foreach ($part in $parts) {
    $partPath = Join-Path $tempDir $part
    Write-Host "Downloading $part ..."
    Invoke-WebRequest -Uri "$baseUrl/$part" -OutFile $partPath
    [void]$builder.Append([System.IO.File]::ReadAllText($partPath))
}

$base64 = [regex]::Replace($builder.ToString(), '\s', '')
$zipPath = Join-Path $outputDir "kiss-team-showcase-0.3.8.zip"
[System.IO.File]::WriteAllBytes($zipPath, [System.Convert]::FromBase64String($base64))

# Validate the ZIP archive using .NET's ZIP reader.
Add-Type -AssemblyName System.IO.Compression.FileSystem
$archive = [System.IO.Compression.ZipFile]::OpenRead($zipPath)
try {
    if ($archive.Entries.Count -lt 10) { throw "The reconstructed archive appears incomplete." }
    Write-Host "Verified archive with $($archive.Entries.Count) entries."
}
finally {
    $archive.Dispose()
}
Write-Host "Created: $zipPath"
