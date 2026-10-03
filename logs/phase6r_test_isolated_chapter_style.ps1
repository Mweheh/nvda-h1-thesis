$ErrorActionPreference='Stop'
$root='E:\Thesis';$wordApp=$null;$wordDoc=$null
if(@(Get-Process WINWORD -ErrorAction SilentlyContinue).Count -gt 0){throw 'Word is open; candidate test not started'}
try {
 $wordApp=New-Object -ComObject Word.Application
 $wordApp.Visible=$false;$wordApp.DisplayAlerts=0;$wordApp.AutomationSecurity=3
 $wordDoc=$wordApp.Documents.Open("$root\logs\phase6r_isolated_chapter_style_candidate.docx",$false,$false)
 $headings=@()
 foreach($p in $wordDoc.Paragraphs){
  if($p.OutlineLevel -eq 1){
   $list=$p.Range.ListFormat
   $headings += [ordered]@{text=$p.Range.Text.Trim();list_type=$list.ListType;list_string=$list.ListString;linked_style=if($list.ListType -eq 4){$list.ListTemplate.ListLevels.Item(1).LinkedStyle}else{''}}
  }
 }
 foreach($story in $wordDoc.StoryRanges){$range=$story;while($null -ne $range){$range.Fields.Update()|Out-Null;$range=$range.NextStoryRange}}
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Repaginate()
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Save()
 $info=[ordered]@{pages=$wordDoc.ComputeStatistics(2);headings=$headings;pdf_export_attempted=$false}
 $wordDoc.Close(0);$wordDoc=$null;$wordApp.Quit();$wordApp=$null
 $info.sha256=(Get-FileHash -LiteralPath "$root\logs\phase6r_isolated_chapter_style_candidate.docx" -Algorithm SHA256).Hash.ToLower()
 $info | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath "$root\logs\phase6r_isolated_chapter_style_candidate_native.json" -Encoding UTF8
 $info | ConvertTo-Json -Depth 6
}finally{if($wordDoc){$wordDoc.Close(0)};if($wordApp){$wordApp.Quit()}}

