$ErrorActionPreference='Stop'
$root='E:\Thesis';$progress="$root\logs\phase6r_native_pagination_progress.txt";$record="$root\logs\phase6r_native_pagination.json";$wordApp=$null;$wordDoc=$null
$prior=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
if($prior.Count -gt 0){throw 'User Word session open; native refresh not started'}
'creating_word_application' | Set-Content -LiteralPath $progress
try {
 $wordApp=New-Object -ComObject Word.Application
 @(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object {$_.Id -notin $prior} | Select-Object Id,StartTime) | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_native_pagination_owned.json"
 $wordApp.Visible=$false;$wordApp.DisplayAlerts=0;$wordApp.AutomationSecurity=3
 'opening_scoped_repair' | Set-Content -LiteralPath $progress
 $wordDoc=$wordApp.Documents.Open("$root\working\SKRIPSI_MASTER_WORKING.docx",$false,$false)
 'refreshing_native_fields_lists' | Set-Content -LiteralPath $progress
 foreach($story in $wordDoc.StoryRanges){$range=$story;while($null -ne $range){$range.Fields.Update() | Out-Null;$range=$range.NextStoryRange}}
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Repaginate()
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Save()
 $info=[ordered]@{renderer='Microsoft Word native COM field refresh only; user exports PDF';pages=$wordDoc.ComputeStatistics(2);sections=$wordDoc.Sections.Count;contents=$wordDoc.TablesOfContents.Count;figure_table_lists=$wordDoc.TablesOfFigures.Count;list_separator=$wordApp.International(17);fields_updated=$true;saved=$true;closed_cleanly=$false;pdf_export_attempted=$false}
 $info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'closing_saved_manuscript' | Set-Content -LiteralPath $progress
 $wordDoc.Close(0);$wordDoc=$null;$wordApp.Quit();$wordApp=$null
 $info.closed_cleanly=$true;$info.working_sha256=(Get-FileHash -LiteralPath "$root\working\SKRIPSI_MASTER_WORKING.docx" -Algorithm SHA256).Hash.ToLower();$info | ConvertTo-Json | Set-Content -LiteralPath $record -Encoding UTF8
 'complete' | Set-Content -LiteralPath $progress
 $info | ConvertTo-Json
} catch {
 [ordered]@{status='FAIL';stage=[string](Get-Content -LiteralPath $progress -Raw);error=$_.Exception.Message} | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_native_pagination_error.json" -Encoding UTF8
 throw
} finally {
 if($wordDoc){try{$wordDoc.Close(0)}catch{}}
 if($wordApp){try{$wordApp.Quit()}catch{}}
}