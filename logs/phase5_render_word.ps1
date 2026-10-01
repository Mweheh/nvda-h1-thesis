$ErrorActionPreference='Stop'
$qaDir=Join-Path $env:TEMP 'nvda-phase5-approved-render'
New-Item -ItemType Directory -Force -Path $qaDir | Out-Null
$wordApp=$null; $wordDoc=$null; $ownedWordIds=@()
$previousWordIds=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
try {
 $wordApp=New-Object -ComObject Word.Application
 $wordApp.Visible=$false; $wordApp.DisplayAlerts=0; $wordApp.AutomationSecurity=3; $wordApp.Options.UpdateLinksAtOpen=$false; $wordApp.Options.BackgroundSave=$false
 $ownedWordIds=@(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object {$_.Id -notin $previousWordIds} | ForEach-Object Id)
 $wordDoc=$wordApp.Documents.Open('E:\Thesis\working\SKRIPSI_MASTER_WORKING.docx',$false,$false)
 Write-Output 'Working manuscript opened'
 $wordDoc.Fields.Update() | Out-Null
 foreach ($toc in $wordDoc.TablesOfContents) { $toc.Update() }
 foreach ($tof in $wordDoc.TablesOfFigures) { $tof.Update() }
 $wordDoc.Repaginate(); $wordDoc.Save(); Write-Output 'Fields updated and synchronous save complete'
 $pdf=Join-Path $qaDir 'manuscript.pdf'
 $wordDoc.ExportAsFixedFormat($pdf,17)
 $info=[ordered]@{renderer='Microsoft Word native COM';pages=$wordDoc.ComputeStatistics(2);tables=$wordDoc.Tables.Count;inline_shapes=$wordDoc.InlineShapes.Count;contents=$wordDoc.TablesOfContents.Count;figure_table_lists=$wordDoc.TablesOfFigures.Count;pdf=$pdf;opened=$true;field_update=$true;cleanup='Stop only this newly created hidden Word process after synchronous save and completed export; avoids prior Close RPC stall'}
 $info | ConvertTo-Json | Set-Content -LiteralPath 'E:\Thesis\logs\phase5_word_render.json' -Encoding UTF8
 $info | ConvertTo-Json
} finally {
 if($ownedWordIds.Count -gt 0){foreach($wordPid in $ownedWordIds){Stop-Process -Id $wordPid -Force -ErrorAction SilentlyContinue}}
 else {if($wordDoc){$wordDoc.Close(0)};if($wordApp){$wordApp.Quit()}}
}
