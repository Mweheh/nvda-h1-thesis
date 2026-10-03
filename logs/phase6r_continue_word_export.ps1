$ErrorActionPreference='Stop'
$root='E:\Thesis';$progress="$root\logs\phase6r_continue_word_progress.txt";$record="$root\logs\phase6r_continue_word_render.json"
$qaDir=Join-Path $env:TEMP 'nvda-phase6r-continuation-qa'
New-Item -ItemType Directory -Force -Path $qaDir | Out-Null
$wordApp=$null;$wordDoc=$null;$info=$null
$priorIds=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
if($priorIds.Count -gt 0){throw 'Existing user Word session detected; no automation started.'}
'creating_word_application' | Set-Content -LiteralPath $progress
try {
 $wordApp=New-Object -ComObject Word.Application
 @(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object {$_.Id -notin $priorIds} | Select-Object Id,StartTime) | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_continue_word_owned_process.json"
 $wordApp.Visible=$false;$wordApp.DisplayAlerts=0;$wordApp.AutomationSecurity=3
 'opening_working_manuscript' | Set-Content -LiteralPath $progress
 $wordDoc=$wordApp.Documents.Open("$root\working\SKRIPSI_MASTER_WORKING.docx",$false,$false)
 'updating_fields' | Set-Content -LiteralPath $progress
 foreach($story in $wordDoc.StoryRanges){$range=$story;while($null -ne $range){$range.Fields.Update() | Out-Null;$range=$range.NextStoryRange}}
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 'repaginating_saving' | Set-Content -LiteralPath $progress
 $wordDoc.Repaginate();$wordDoc.Save()
 $pdf=Join-Path $qaDir 'recovered_final.pdf'
 $info=[ordered]@{renderer='Microsoft Word native COM';pages=$wordDoc.ComputeStatistics(2);tables=$wordDoc.Tables.Count;inline_shapes=$wordDoc.InlineShapes.Count;contents=$wordDoc.TablesOfContents.Count;figure_table_lists=$wordDoc.TablesOfFigures.Count;pdf=$pdf;field_update=$true;save=$true;working_sha256='CAPTURE_AFTER_CLOSE';export_complete=$false;closed_cleanly=$false}
 $info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'exporting_pdf' | Set-Content -LiteralPath $progress
 $wordDoc.ExportAsFixedFormat($pdf,17)
 $info.export_complete=$true;$info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'closing_document' | Set-Content -LiteralPath $progress
 $wordDoc.Close(0);$wordDoc=$null;$wordApp.Quit();$wordApp=$null
 $info.closed_cleanly=$true;$info.working_sha256=(Get-FileHash -LiteralPath "$root\working\SKRIPSI_MASTER_WORKING.docx" -Algorithm SHA256).Hash.ToLower();$info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'complete' | Set-Content -LiteralPath $progress
 $info | ConvertTo-Json
} catch {
 [ordered]@{status='FAIL';stage=(Get-Content -LiteralPath $progress -Raw);error=$_.Exception.Message} | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_continue_word_error.json" -Encoding UTF8
 throw
} finally {
 if($wordDoc){try{$wordDoc.Close(0)}catch{}}
 if($wordApp){try{$wordApp.Quit()}catch{}}
}