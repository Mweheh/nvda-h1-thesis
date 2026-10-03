$ErrorActionPreference='Stop'
$qaDir=Join-Path $env:TEMP 'nvda-phase6-approved-render'
New-Item -ItemType Directory -Force -Path $qaDir | Out-Null
$wordApp=$null;$wordDoc=$null;$ownedWordIds=@()
$previousWordIds=@(Get-Process WINWORD -ErrorAction SilentlyContinue | ForEach-Object Id)
try {
 'launching_safe_document' | Set-Content -LiteralPath 'E:\Thesis\logs\phase6_render_progress.txt'
 $ownedLaunch=Start-Process -FilePath 'C:\Program Files\Microsoft Office\Root\Office16\WINWORD.EXE' -ArgumentList '/safe','/n','"E:\Thesis\working\SKRIPSI_MASTER_WORKING.docx"' -WindowStyle Hidden -PassThru
 $ownedWordIds=@($ownedLaunch.Id)
 $ownedLaunch.Id | Set-Content -LiteralPath 'E:\Thesis\logs\phase6_word_owned_pid.txt'
 Start-Sleep -Milliseconds 1500
 Add-Type -AssemblyName Microsoft.VisualBasic
 'binding_document_moniker' | Set-Content -LiteralPath 'E:\Thesis\logs\phase6_render_progress.txt'
 $wordDoc=[Microsoft.VisualBasic.Interaction]::GetObject('E:\Thesis\working\SKRIPSI_MASTER_WORKING.docx')
 $wordApp=$wordDoc.Application
 $wordApp.Visible=$false;$wordApp.DisplayAlerts=0;$wordApp.AutomationSecurity=3;$wordApp.Options.UpdateLinksAtOpen=$false;$wordApp.Options.BackgroundSave=$false
 $ownedWordIds=@($ownedLaunch.Id)
 # Already bound to the canonical document
 $wordDoc.Fields.Update() | Out-Null
 foreach($toc in $wordDoc.TablesOfContents){$toc.Update()}
 foreach($tof in $wordDoc.TablesOfFigures){$tof.Update()}
 $wordDoc.Repaginate()
 $locationFields=@()
 # Prefix cached PAGEREF results using the actual section and adjusted page number.
 # Locks protect this verified display from automatic updates; rerun this script for a later refresh.
 $listRanges=@()
 foreach($toc in $wordDoc.TablesOfContents){$listRanges+=$toc.Range}
 foreach($tof in $wordDoc.TablesOfFigures){$listRanges+=$tof.Range}
 foreach($listRange in $listRanges){
  foreach($paragraph in $listRange.Paragraphs){
   foreach($field in $paragraph.Range.Fields){
    $code=$field.Code.Text
    if($code -match 'PAGEREF\s+(\S+)'){
     $bookmarkName=$Matches[1]
     if($wordDoc.Bookmarks.Exists($bookmarkName)){
      $target=$wordDoc.Bookmarks.Item($bookmarkName).Range
      $section=$target.Information(2);$adjusted=$target.Information(1)
      $prefix=@('','','I-','II-','III-','IV-','V-')[$section]
      if($section -ge 2 -and $section -le 6){$field.Result.Text="$prefix$adjusted";$field.Locked=$true}
      elseif($section -eq 7){$field.Result.Text='';$field.Locked=$true}
      $locationFields+=[ordered]@{bookmark=$bookmarkName;section=$section;adjusted_page=$adjusted;display=$field.Result.Text;heading=[string]$target.Text}
     }
    }
   }
  }
 }
 $wordDoc.Repaginate();$wordDoc.Save()
 $pdf=Join-Path $qaDir 'manuscript.pdf';$wordDoc.ExportAsFixedFormat($pdf,17)
 $info=[ordered]@{renderer='Microsoft Word native COM';pages=$wordDoc.ComputeStatistics(2);tables=$wordDoc.Tables.Count;inline_shapes=$wordDoc.InlineShapes.Count;sections=$wordDoc.Sections.Count;contents=$wordDoc.TablesOfContents.Count;figure_table_lists=$wordDoc.TablesOfFigures.Count;pdf=$pdf;opened=$true;field_update=$true;pagination_display_refresh=$locationFields;cleanup='Only newly created hidden Word instance stopped after synchronous save and completed export'}
 $info | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath 'E:\Thesis\logs\phase6_word_render.json' -Encoding UTF8
 Write-Output "Rendered pages: $($info.pages); list locator fields: $($locationFields.Count)"
}finally{
 if($ownedWordIds.Count -gt 0){foreach($wordPid in $ownedWordIds){Stop-Process -Id $wordPid -Force -ErrorAction SilentlyContinue}}
 else{if($wordDoc){$wordDoc.Close(0)};if($wordApp){$wordApp.Quit()}}
}



