param(
    [Parameter(Mandatory=$true)][string]$Pptx,
    [Parameter(Mandatory=$true)][string]$ReportPath,
    [ValidateRange(0,1)][double]$TolerancePt = 0.5
)
$ErrorActionPreference = 'Stop'
$inputFile = (Resolve-Path -LiteralPath $Pptx).Path
$outputFile = [IO.Path]::GetFullPath($ReportPath)
if ($inputFile -eq $outputFile) { throw 'ReportPath must not overwrite the PPTX.' }
$records = [Collections.Generic.List[object]]::new()
$unverified = [Collections.Generic.List[object]]::new()
$deck = $null

function Inspect-Shape($shape, [int]$slide, [string]$path, [bool]$rotatedParent, [bool]$tableCell = $false) {
    $name = $path + $shape.Name
    $rotated = $rotatedParent -or ([math]::Abs([double]$shape.Rotation) -gt 0.01)
    if ($shape.Type -eq 6) {
        foreach ($child in $shape.GroupItems) { Inspect-Shape $child $slide ($name + '/') $rotated }
        return
    }
    if ($shape.HasTable) {
        for ($r=1; $r -le $shape.Table.Rows.Count; $r++) {
            for ($c=1; $c -le $shape.Table.Columns.Count; $c++) {
                Inspect-Shape $shape.Table.Cell($r,$c).Shape $slide ($name + "/cell-$r-$c/") $rotated $true
            }
        }
        return
    }
    if ($shape.HasChart) { $unverified.Add(@{slide=$slide;name=$name;reason='Chart labels require a separate check.'}) }
    if (-not $shape.HasTextFrame -or -not $shape.TextFrame.HasText) { return }
    if ($rotated) { $unverified.Add(@{slide=$slide;name=$name;reason='Rotated text requires a local-coordinate check.'}); return }
    $tf = $shape.TextFrame
    $text = $tf.TextRange
    $availableH = [double]$shape.Height - $tf.MarginTop - $tf.MarginBottom
    $availableW = [double]$shape.Width - $tf.MarginLeft - $tf.MarginRight
    $top = [double]$shape.Top + $tf.MarginTop
    $left = [double]$shape.Left + $tf.MarginLeft
    $bottom = [double]$shape.Top + $shape.Height - $tf.MarginBottom
    $right = [double]$shape.Left + $shape.Width - $tf.MarginRight
    $heightFits = [double]$text.BoundHeight -le ($availableH + $TolerancePt)
    $widthFits = [double]$text.BoundWidth -le ($availableW + $TolerancePt)
    $edgesFit = ([double]$text.BoundTop -ge ($top - $TolerancePt)) -and
        ([double]$text.BoundLeft -ge ($left - $TolerancePt)) -and
        (([double]$text.BoundTop + $text.BoundHeight) -le ($bottom + $TolerancePt)) -and
        (([double]$text.BoundLeft + $text.BoundWidth) -le ($right + $TolerancePt))
    $autoSize = [int]$shape.TextFrame2.AutoSize
    # PowerPoint returns table-cell BoundTop/Left in a different frame (often 0/left margin).
    # Compare dimensions for cells; confirm edge positioning in the rendered slide.
    if ($tableCell) { $edgesFit = $null }
    $records.Add([ordered]@{
        slide=$slide;name=$name;text=$text.Text
        shape_height_pt=[double]$shape.Height;shape_width_pt=[double]$shape.Width
        available_height_pt=$availableH;available_width_pt=$availableW
        text_height_pt=[double]$text.BoundHeight;text_width_pt=[double]$text.BoundWidth
        margin_top_pt=[double]$tf.MarginTop;margin_bottom_pt=[double]$tf.MarginBottom
        text_top_pt=[double]$text.BoundTop;text_left_pt=[double]$text.BoundLeft
        inner_top_pt=$top;inner_left_pt=$left;inner_bottom_pt=$bottom;inner_right_pt=$right
        autosize=$autoSize;height_fits=$heightFits;width_fits=$widthFits;edges_fit=$edgesFit
        edge_check=$(if ($tableCell) {'visual_only_table_cell'} else {'slide_coordinates'})
        pass=($heightFits -and $widthFits -and ($tableCell -or $edgesFit) -and $autoSize -ne 2)
    })
}

try {
    $app = New-Object -ComObject PowerPoint.Application
    $deck = $app.Presentations.Open($inputFile,-1,0,0)
    for ($i=1; $i -le $deck.Slides.Count; $i++) {
        foreach ($shape in $deck.Slides.Item($i).Shapes) { Inspect-Shape $shape $i '' $false }
    }
    $failed = @($records | Where-Object { -not $_.pass })
    $result = [ordered]@{
        source_sha256=(Get-FileHash -LiteralPath $inputFile -Algorithm SHA256).Hash.ToLower()
        powerpoint_version=$app.Version;tolerance_pt=$TolerancePt
        checked_count=$records.Count;failed_count=$failed.Count;unverified_count=$unverified.Count
        pass=($records.Count -gt 0 -and $failed.Count -eq 0 -and $unverified.Count -eq 0)
        coverage='Unrotated text frames and grouped text: dimensions and edges. Table cells: dimensions only, edges require visual review. Not notes, images or visual collisions.'
        records=@($records.ToArray());unverified=@($unverified.ToArray())
    }
    $result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $outputFile -Encoding utf8
    Write-Output ("Text frames: {0}; failed: {1}; unverified: {2}" -f $records.Count,$failed.Count,$unverified.Count)
    if (-not $result.pass) { exit 1 }
} finally {
    if ($null -ne $deck) { $deck.Close() }
}
