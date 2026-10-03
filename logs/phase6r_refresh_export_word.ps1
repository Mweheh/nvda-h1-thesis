$ErrorActionPreference='Stop'
$progress='E:\Thesis\logs\phase6r_word_progress.txt'
$record='E:\Thesis\logs\phase6r_word_render.json'
$qaDir=Join-Path $env:TEMP 'nvda-phase6r-recovery-qa'
New-Item -ItemType Directory -Force -Path $qaDir | Out-Null
$wordApp=$null; $wordDoc=$null
$priorIds=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
'creating_word_application' | Set-Content -LiteralPath $progress
try {
 $wordApp=New-Object -ComObject Word.Application
 $owned=@(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object {$_.Id -notin $priorIds} | Select-Object Id,StartTime)
 $owned | ConvertTo-Json | Set-Content -LiteralPath 'E:\Thesis\logs\phase6r_word_owned_process.json'
 $wordApp.Visible=$false; $wordApp.DisplayAlerts=0; $wordApp.AutomationSecurity=3
 'opening_recovered_manuscript' | Set-Content -LiteralPath $progress
 $wordDoc=$wordApp.Documents.Open('E:\Thesis\working\SKRIPSI_MASTER_WORKING.docx',$false,$false)
 'updating_fields' | Set-Content -LiteralPath $progress
 foreach($story in $wordDoc.StoryRanges){$range=$story; while($null -ne $range){$range.Fields.Update() | Out-Null; $range=$range.NextStoryRange}}
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Repaginate(); $wordDoc.Save()
 'exporting_pdf' | Set-Content -LiteralPath $progress
 $pdf=Join-Path $qaDir 'recovered_manuscript.pdf'
 $wordDoc.ExportAsFixedFormat($pdf,17)
 $info=[ordered]@{renderer='Microsoft Word native COM';pages=$wordDoc.ComputeStatistics(2);tables=$wordDoc.Tables.Count;inline_shapes=$wordDoc.InlineShapes.Count;contents=$wordDoc.TablesOfContents.Count;figure_table_lists=$wordDoc.TablesOfFigures.Count;pdf=$pdf;field_update=$true;save=$true;closed_cleanly=$false}
 $info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'closing_document' | Set-Content -LiteralPath $progress
 $wordDoc.Close(0); $wordDoc=$null; $wordApp.Quit(); $wordApp=$null
 $info.closed_cleanly=$true; $info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'complete' | Set-Content -LiteralPath $progress
 $info | ConvertTo-Json
} catch {
 [ordered]@{status='FAIL';stage=(Get-Content -LiteralPath $progress -Raw);error=$_.Exception.Message} | ConvertTo-Json | Set-Content -LiteralPath 'E:\Thesis\logs\phase6r_word_error.json' -Encoding UTF8
 throw
} finally {
 if($wordDoc){try{$wordDoc.Close(0)}catch{}}
 if($wordApp){try{$wordApp.Quit()}catch{}}
}