$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = 'c:\Users\sachin\OneDrive\Desktop\SentinalAI\SentinelAI_Project_Report.docx'
$pdfPath = 'c:\Users\sachin\OneDrive\Desktop\SentinalAI\SentinelAI_Project_Report.pdf'
$doc = $word.Documents.Open($docPath)
$doc.ExportAsFixedFormat($pdfPath, 17)
$doc.Close($false)
$word.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
Write-Output "Successfully exported $pdfPath"
