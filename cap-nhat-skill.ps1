# Tao junction cho skill moi them vao D:\EDIT VIDEO CLAUDE\SKILLS-AI
# va xoa junction cua skill da bi xoa o thu muc goc.
# Chay: chuot phai > Run with PowerShell, hoac: powershell -ExecutionPolicy Bypass -File "D:\Editor Huy\cap-nhat-skill.ps1"
$src = "D:\EDIT VIDEO CLAUDE\SKILLS-AI"
$dst = Join-Path $PSScriptRoot ".claude\skills"
New-Item -ItemType Directory -Force $dst | Out-Null
$added = 0; $removed = 0
Get-ChildItem $src -Directory | Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") } | ForEach-Object {
    $link = Join-Path $dst $_.Name
    if (-not (Test-Path $link)) { New-Item -ItemType Junction -Path $link -Target $_.FullName | Out-Null; $added++; "Them: $($_.Name)" }
}
Get-ChildItem $dst | Where-Object { $_.LinkType -eq "Junction" -and -not (Test-Path (Join-Path $_.FullName "SKILL.md")) } | ForEach-Object {
    cmd /c rmdir "`"$($_.FullName)`"" | Out-Null; $removed++; "Bo: $($_.Name)"
}
$total = (Get-ChildItem $dst | Where-Object { Test-Path (Join-Path $_.FullName "SKILL.md") }).Count
"Xong. Them $added, bo $removed. Tong so skill: $total"
