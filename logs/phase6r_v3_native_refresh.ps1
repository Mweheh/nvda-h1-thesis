$ErrorActionPreference='Stop'
$root='E:\Thesis';$progress="$root\logs\phase6r_v3_word_progress.txt";$record="$root\logs\phase6r_v3_native_candidate.json"
$prior=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
if($prior.Count -gt 0){throw 'Existing user Word session; automation not started.'}
$app=$null;$doc=$null
try {
 'creating_word' | Set-Content -LiteralPath $progress
 $app=New-Object -ComObject Word.Application
 $app.Visible=$false;$app.DisplayAlerts=0;$app.AutomationSecurity=3
 @(Get-Process WINWORD -ErrorAction SilentlyContinue | Where-Object {$_.Id -notin $prior} | Select-Object Id,StartTime) | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_v3_word_owned_process.json"
 'opening_disposable_candidate' | Set-Content -LiteralPath $progress
 $doc=$app.Documents.Open("$root\logs\phase6r_v3_local_candidate.docx",$false,$false)
 'updating_all_native_fields' | Set-Content -LiteralPath $progress
 foreach($story in $doc.StoryRanges){$r=$story;while($null -ne $r){$r.Fields.Update() | Out-Null;$r=$r.NextStoryRange}}
 foreach($toc in $doc.TablesOfContents){$toc.Update()}
 foreach($tof in $doc.TablesOfFigures){$tof.Update()}
 'applying_one_TOC_paragraph_tab_fix' | Set-Content -LiteralPath $progress
 $matches=@()
 foreach($p in $doc.Paragraphs){if($p.Range.Text.Trim().StartsWith('2.1.2 Analisis Teknikal dan Rekayasa Fitur') -and $p.Style.NameLocal -like 'TOC*'){$matches+=,$p}}
 if($matches.Count -ne 1){throw "Expected1TOC entry, found$($matches.Count)"}
 $entry=$matches[0];$entry.Format.RightIndent=36
 $entry.Format.TabStops.Add(396.35,2,1) | Out-Null
 foreach($toc in $doc.TablesOfContents){$toc.UpdatePageNumbers()}
 'repaginating_and_recording_ranges' | Set-Content -LiteralPath $progress
 $doc.Repaginate()
 $ranges=@();$lastParagraph=$null
 foreach($p in $doc.Paragraphs){
  $t=$p.Range.Text.Trim()
  if($t.StartsWith('Tabel 3.5 ') -or $t.StartsWith('Tabel 3.6 ') -or $t.StartsWith('Prediksi per tanggal, metrik, hiperparameter') -or $t -eq 'HASIL DAN PEMBAHASAN' -or $t.StartsWith('3.8 Evaluasi') -or $t.StartsWith('Lampiran ') -or $t -eq 'LAMPIRAN'){
   $r=$p.Range.Duplicate;$r.End=$r.End-1;$s=$r.Duplicate;$s.End=$s.Start
   $ranges+=,[ordered]@{text=$t;startPage=$s.Information(3);endPage=$r.Information(3);lines=$r.ComputeStatistics(1);keepNext=$p.Format.KeepWithNext;keepTogether=$p.Format.KeepTogether;pageBreakBefore=$p.Format.PageBreakBefore;widowControl=$p.Format.WidowControl}
  }
 }
 $tables=@()
 foreach($tb in $doc.Tables){$r=$tb.Range.Duplicate;$r.End=$r.End-1;$s=$r.Duplicate;$s.End=$s.Start;$tables+=,[ordered]@{firstText=$tb.Cell(1,1).Range.Text.Trim();rows=$tb.Rows.Count;startPage=$s.Information(3);endPage=$r.Information(3);heightPoints=($r.Information(6)-$s.Information(6))}}
 $contents=@();foreach($toc in $doc.TablesOfContents){$contents+=,[ordered]@{code=$toc.Range.Fields.Item(1).Code.Text;text=$toc.Range.Text}}
 $info=[ordered]@{status='NATIVE_CANDIDATE_REFRESHED_NOT_PDF_PASS';pages=$doc.ComputeStatistics(2);WordVersion=$app.Version;tables=$tables;contents=$contents;focusedParagraphs=$ranges;targetTOC=[ordered]@{text=$entry.Range.Text;rightIndent=$entry.Format.RightIndent;tabPositions=@($entry.Format.TabStops | ForEach-Object Position)};saved=$false;closed=$false}
 'saving_candidate' | Set-Content -LiteralPath $progress
 $doc.Save();$info.saved=$true;$info | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath $record -Encoding utf8
 $doc.Close(0);$doc=$null;$app.Quit();$app=$null;$info.closed=$true;$info.candidate_sha256=(Get-FileHash -LiteralPath "$root\logs\phase6r_v3_local_candidate.docx" -Algorithm SHA256).Hash.ToLower();$info | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath $record -Encoding utf8
 'complete' | Set-Content -LiteralPath $progress
 $info | ConvertTo-Json -Depth 7
} catch {
 [ordered]@{status='FAIL';stage=(Get-Content -LiteralPath $progress -Raw);error=$_.Exception.Message} | ConvertTo-Json | Set-Content -LiteralPath "$root\logs\phase6r_v3_native_error.json" -Encoding utf8
 throw
} finally {
 if($doc){try{$doc.Close(0)}catch{}}
 if($app){try{$app.Quit()}catch{}}
}
