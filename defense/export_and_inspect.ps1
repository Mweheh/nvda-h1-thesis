param([string]$Deck='E:\Thesis\defense\SKRIPSI_DEFENSE_FINAL.pptx')
$ErrorActionPreference='Stop'
$qaRoot='E:\Thesis\defense\qa'
$officeApp=New-Object -ComObject PowerPoint.Application
$deckObject=$null
try {
  $deckObject=$officeApp.Presentations.Open($Deck,-1,0,0)
  $report=[ordered]@{engine='Microsoft PowerPoint native Office';version=$officeApp.Version;slides=$deckObject.Slides.Count;width_pt=$deckObject.PageSetup.SlideWidth;height_pt=$deckObject.PageSetup.SlideHeight;slide_details=@();overflow=@();offslide=@()}
  foreach($slideItem in $deckObject.Slides) {
    $detail=[ordered]@{number=$slideItem.SlideIndex;shapes=$slideItem.Shapes.Count;tables=0;charts=0;text=@()}
    foreach($shapeItem in $slideItem.Shapes) {
      if($shapeItem.Left -lt -0.5 -or $shapeItem.Top -lt -0.5 -or ($shapeItem.Left+$shapeItem.Width) -gt ($report.width_pt+0.5) -or ($shapeItem.Top+$shapeItem.Height) -gt ($report.height_pt+0.5)) {$report.offslide+=@{slide=$slideItem.SlideIndex;shape=$shapeItem.Name}}
      if($shapeItem.HasTable -eq -1){$detail.tables++}
      if($shapeItem.HasChart -eq -1){$detail.charts++}
      if($shapeItem.HasTextFrame -eq -1 -and $shapeItem.TextFrame2.HasText -eq -1) {
        $tr=$shapeItem.TextFrame2.TextRange
        $detail.text+=@{shape=$shapeItem.Name;text=$tr.Text;size_pt=$tr.Font.Size;height_pt=$shapeItem.Height;bound_height_pt=$tr.BoundHeight;width_pt=$shapeItem.Width;bound_width_pt=$tr.BoundWidth}
        if($tr.BoundHeight -gt ($shapeItem.Height+1) -or $tr.BoundWidth -gt ($shapeItem.Width+1)) {$report.overflow+=@{slide=$slideItem.SlideIndex;shape=$shapeItem.Name;text=$tr.Text;height=$shapeItem.Height;bound_height=$tr.BoundHeight;width=$shapeItem.Width;bound_width=$tr.BoundWidth}}
      }
    }
    $report.slide_details+=,$detail
  }
  $pdfPath='E:\Thesis\defense\SKRIPSI_DEFENSE_FINAL.pdf'
  $deckObject.SaveAs($pdfPath,32)
  # Check editing/resizing only in memory and in a disposable copy; final PPTX stays unchanged.
  $primaryTable=$null; $rmseShape=$null
  foreach($candidateShape in $deckObject.Slides.Item(8).Shapes){if($candidateShape.HasTable -eq -1){$primaryTable=$candidateShape.Table;break}}
  foreach($candidateShape in $deckObject.Slides.Item(9).Shapes){if($candidateShape.HasChart -eq -1){$rmseShape=$candidateShape;break}}
  if($null -eq $primaryTable -or $null -eq $rmseShape){throw 'Required editable objects absent'}
  $primaryTable.Cell(2,2).Shape.TextFrame.TextRange.Text='36.75'
  $originalChartWidth=[double]$rmseShape.Width
  $rmseShape.Width=$originalChartWidth+10
  $rmseShape.Width=$originalChartWidth
  $rmseShape.Chart.SeriesCollection(1).Name='RMSE'
  $editablePath=Join-Path $env:TEMP 'nvda-phase7b\editable_check.pptx'
  $deckObject.SaveCopyAs($editablePath,24)
  $reopened=$officeApp.Presentations.Open($editablePath,-1,0,0)
  try {
    $tablesReopened=0;$chartsReopened=0
    foreach($shape in $reopened.Slides.Item(8).Shapes){if($shape.HasTable -eq -1){$tablesReopened++}}
    foreach($number in @(9,10)){foreach($shape in $reopened.Slides.Item($number).Shapes){if($shape.HasChart -eq -1){$chartsReopened++}}}
    $report.editable_test=@{native_table_edit=$true;native_chart_resize=$true;native_series_name_edit=$true;save_copy_and_reopen=$true;tables_slide8=$tablesReopened;charts_slides9_10=$chartsReopened}
    if($tablesReopened -ne 1 -or $chartsReopened -ne 2){throw 'Editable native objects lost on test-copy roundtrip'}
  } finally {$reopened.Close()}
  $report.pdf_path=$pdfPath
  $report | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $qaRoot 'office_validation.json') -Encoding utf8
  Write-Output ('Native Office exported '+$report.slides+' slides; text overflow='+$report.overflow.Count+'; offslide='+$report.offslide.Count)
} finally {
  if($null -ne $deckObject){$deckObject.Close()}
  if($officeApp.Presentations.Count -eq 0){$officeApp.Quit()}
  [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($officeApp) | Out-Null
}
