$ErrorActionPreference='Stop'
$root='E:\Thesis';$progress="$root\logs\phase6r_v3_final_word_progress.txt";$record="$root\logs\phase6r_v3_final_native.json"
if(@(Get-Process WINWORD -ErrorAction SilentlyContinue).Count -gt 0){throw 'Existing user Word session; not started.'}
$app=$null;$doc=$null
try {
 'creating_word' | Set-Content -LiteralPath $progress
 $app=New-Object -ComObject Word.Application;$app.Visible=$false;$app.DisplayAlerts=0;$app.AutomationSecurity=3
 Get-Process WINWORD | Select-Object Id,StartTime | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_v3_final_word_owned_process.json"
 'opening_candidate' | Set-Content -LiteralPath $progress
 $doc=$app.Documents.Open("$root\logs\phase6r_v3_local_candidate.docx",$false,$false)
 'updating_native_fields' | Set-Content -LiteralPath $progress
 foreach($story in $doc.StoryRanges){$r=$story;while($null -ne $r){$r.Fields.Update() | Out-Null;$r=$r.NextStoryRange}}
 foreach($toc in $doc.TablesOfContents){$toc.Update()};foreach($tof in $doc.TablesOfFigures){$tof.Update()}
 'one_entry_direct_tab_properties' | Set-Content -LiteralPath $progress
 $rng=$doc.TablesOfContents.Item(1).Range.Duplicate;$rng.Find.ClearFormatting();$rng.Find.Text='2.1.2 Analisis Teknikal dan Rekayasa Fitur';$rng.Find.Forward=$true;$rng.Find.Wrap=0;$rng.Find.MatchWildcards=$false
 if(-not $rng.Find.Execute()){throw 'ExactTOC entry not found.'}
 $p=$rng.Paragraphs.Item(1);$style=$p.Style;$auto=$style.AutomaticallyUpdate;$style.AutomaticallyUpdate=$false
 $p.Format.RightIndent=36;$p.Format.TabStops.Add(396.35,2,1) | Out-Null;$style.AutomaticallyUpdate=$auto
 foreach($toc in $doc.TablesOfContents){$toc.UpdatePageNumbers()}
 $doc.Repaginate()
 $pageText=@()
 foreach($n in @(8,13,42,43,44,45)){
  $s=$doc.GoTo(1,1,$n).Start;$e=$doc.GoTo(1,1,($n+1)).Start
  $r=$doc.Range($s,$e);$pageText+=,[ordered]@{page=$n;text=$r.Text;lines=$r.ComputeStatistics(1)}
 }
 'saving_verified_candidate' | Set-Content -LiteralPath $progress
 $doc.Save()
 $info=[ordered]@{status='NATIVE_REFRESH_SAVED_PDF_PENDING';pages=$doc.ComputeStatistics(2);fields_refreshed=$true;pageTexts=$pageText;targetTOC=[ordered]@{text=$p.Range.Text;rightIndent=$p.Format.RightIndent};saved=$true;export_success=$false;pdf="$root\logs\phase6r_manual_word_export_v3.pdf";closed=$false}
 $info | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $record -Encoding utf8
 'exporting_pdf_v3' | Set-Content -LiteralPath $progress
 $doc.ExportAsFixedFormat($info.pdf,17)
 $info.export_success=$true
 $doc.Close(0);$doc=$null;$app.Quit();$app=$null;$info.closed=$true;$info.status='NATIVE_EXPORT_COMPLETE_VISUAL_QA_PENDING';$info.candidate_sha256=(Get-FileHash -LiteralPath "$root\logs\phase6r_v3_local_candidate.docx" -Algorithm SHA256).Hash.ToLower();$info | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $record -Encoding utf8
 'complete' | Set-Content -LiteralPath $progress
 $info | ConvertTo-Json -Depth 5
} catch {
 [ordered]@{status='FAIL';stage=(Get-Content -LiteralPath $progress -Raw);error=$_.Exception.Message} | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_v3_final_native_error.json" -Encoding utf8
 throw
} finally {
 if($doc){try{$doc.Close(0)}catch{}}
 if($app){try{$app.Quit()}catch{}}
}
