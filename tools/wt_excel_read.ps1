# Read computed cell values from an xlsx with the PC's Excel (read-only). Called by wt_make_example.py. Keep ASCII only.
param([Parameter(Mandatory=$true)][string]$Xlsx, [Parameter(Mandatory=$true)][string]$CellsJson, [Parameter(Mandatory=$true)][string]$OutJson)
$ErrorActionPreference = 'Stop'
$cells = Get-Content -LiteralPath $CellsJson -Raw -Encoding UTF8 | ConvertFrom-Json
$errors = @{ -2146826281 = '#DIV/0!'; -2146826246 = '#N/A'; -2146826259 = '#NAME?'; -2146826288 = '#NULL!'; -2146826252 = '#NUM!'; -2146826265 = '#REF!'; -2146826273 = '#VALUE!' }
$excel = New-Object -ComObject Excel.Application
try {
  $excel.Visible = $false
  $excel.DisplayAlerts = $false
  $wb = $excel.Workbooks.Open($Xlsx, 0, $true)
  $excel.CalculateFull()
  $out = @()
  foreach ($c in $cells) {
    $v = $wb.Worksheets.Item($c.sheet).Range($c.cell).Value2
    if ($v -is [int] -and $errors.ContainsKey($v)) { $v = $errors[$v] }
    $out += [pscustomobject]@{ sheet = $c.sheet; cell = $c.cell; value = $v }
  }
  $version = $excel.Version
  $wb.Close($false)
  $json = [pscustomobject]@{ version = $version; cells = $out } | ConvertTo-Json -Depth 4
  [System.IO.File]::WriteAllText($OutJson, $json, (New-Object System.Text.UTF8Encoding($false)))
} finally {
  $excel.Quit()
  [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel)
}
