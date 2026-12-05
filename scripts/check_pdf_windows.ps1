# Open generated PDFs with Windows' native PDF engine, without a GUI or install.
param([string]$RepositoryRoot = (Get-Location).Path)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType=WindowsRuntime]
$null = [Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType=WindowsRuntime]

function Wait-WinRtResult($Operation, [Type]$ResultType) {
    $method = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
        $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1
    } | Select-Object -First 1
    $task = $method.MakeGenericMethod($ResultType).Invoke($null, @($Operation))
    if (-not $task.Wait(15000)) { throw 'Native PDF parsing exceeded 15 seconds.' }
    return $task.Result
}

$results = @()
foreach ($relative in @('D74/day74_case_study.pdf', 'D80/day80_reflection.pdf')) {
    $absolute = Join-Path $RepositoryRoot $relative
    $file = Wait-WinRtResult ([Windows.Storage.StorageFile]::GetFileFromPathAsync($absolute)) ([Windows.Storage.StorageFile])
    $document = Wait-WinRtResult ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])
    $results += [pscustomobject]@{path=$relative; pages=$document.PageCount; status='Opened with native Windows.Data.Pdf parser'}
}
$json = ConvertTo-Json -InputObject $results -Depth 4
[System.IO.File]::WriteAllText((Join-Path $RepositoryRoot 'roadmap_reports/pdf_windows_checks.json'), $json)
Write-Output $json
