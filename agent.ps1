# Yaar Computer Agent — PowerShell (Windows) version, by Harshdeep Singh.
# Chalana:  powershell -ExecutionPolicy Bypass -File agent.ps1
#           powershell -ExecutionPolicy Bypass -File agent.ps1 info
param([string]$Task = "")
function Show-Info {
  $os = Get-CimInstance Win32_OperatingSystem
  $disk = Get-PSDrive C
  "OS: $($os.Caption) | RAM free: $([math]::Round($os.FreePhysicalMemory/1MB,1)) GB / $([math]::Round($os.TotalVisibleMemorySize/1MB,1)) GB | C: free $([math]::Round($disk.Free/1GB,1)) GB"
}
function Invoke-Task([string]$t) {
  $parts = $t.Trim() -split '\s+', 2
  $rest = if ($parts.Count -gt 1) { $parts[1] } else { "" }
  switch ($parts[0].ToLower()) {
    "info"       { Show-Info }
    "shell"      { if ($rest -match 'format|shutdown|del /[sq]') { "Rok diya — khatarnak command." } else { Invoke-Expression $rest } }
    "open"       { Start-Process $rest; "$rest khola" }
    "web"        { Start-Process $rest; "Browser me khola: $rest" }
    "ls"         { Get-ChildItem $(if ($rest) { $rest } else { "." }) | Select-Object -ExpandProperty Name }
    "screenshot" {
      Add-Type -AssemblyName System.Windows.Forms, System.Drawing
      $b = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
      $bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
      [System.Drawing.Graphics]::FromImage($bmp).CopyFromScreen($b.Location, [System.Drawing.Point]::Empty, $b.Size)
      $bmp.Save("$PWD\screenshot.png"); "Screenshot save: $PWD\screenshot.png"
    }
    default { "Try karo: info | shell <command> | open <app> | web <url> | ls <folder> | screenshot" }
  }
}
Write-Host "Yaar Computer Agent (PowerShell) — $(Show-Info)"
if ($Task) { Invoke-Task $Task; exit }
while ($true) {
  $t = Read-Host "`nTask"
  if ($t -in @("exit","quit","band")) { break }
  try { Invoke-Task $t } catch { "Error: $_" }
}
