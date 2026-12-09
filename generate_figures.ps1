Add-Type -AssemblyName System.Drawing

function Draw-RoundedRectangle($graphics, $pen, $brush, $x, $y, $w, $h, $radius) {
    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    $d = $radius * 2
    $path.AddArc($x, $y, $d, $d, 180, 90)
    $path.AddArc($x + $w - $d, $y, $d, $d, 270, 90)
    $path.AddArc($x + $w - $d, $y + $h - $d, $d, $d, 0, 90)
    $path.AddArc($x, $y + $h - $d, $d, $d, 90, 90)
    $path.CloseFigure()
    if ($brush) { $graphics.FillPath($brush, $path) }
    if ($pen) { $graphics.DrawPath($pen, $path) }
    $path.Dispose()
}

$arrowCap = New-Object System.Drawing.Drawing2D.AdjustableArrowCap(4, 5, $true)

# ----------------- FIGURE 2.1: OVERALL ARCHITECTURE -----------------
$bmp1 = New-Object System.Drawing.Bitmap 800, 600
$g1 = [System.Drawing.Graphics]::FromImage($bmp1)
$g1.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g1.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
$g1.Clear([System.Drawing.Color]::White)

$fontTitle = New-Object System.Drawing.Font("Segoe UI", 9, [System.Drawing.FontStyle]::Bold)
$fontRegular = New-Object System.Drawing.Font("Segoe UI", 8, [System.Drawing.FontStyle]::Regular)
$fontSmall = New-Object System.Drawing.Font("Segoe UI", 7.5, [System.Drawing.FontStyle]::Regular)

$penDark = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(60, 60, 60), 1.2)
$penArrow = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(60, 60, 60), 1.2)
$penArrow.CustomEndCap = $arrowCap

$penBlue = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(41, 128, 185), 1.2)
$penGreen = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(39, 174, 96), 1.2)
$penOrange = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(211, 84, 0), 1.2)
$penPurple = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(142, 68, 173), 1.2)
$penPurpleDashed = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(142, 68, 173), 1.2)
$penPurpleDashed.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash

$brushGray = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(245, 247, 250))
$brushBlue = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 225, 242)) # #D9E1F2
$brushYellow = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(254, 249, 231))
$brushPeach = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(253, 237, 236))
$brushGreen = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(212, 239, 223))
$brushPurple = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(244, 236, 247))
$brushText = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(30, 30, 30))

$sf = New-Object System.Drawing.StringFormat
$sf.Alignment = [System.Drawing.StringAlignment]::Center
$sf.LineAlignment = [System.Drawing.StringAlignment]::Center

# Box 0: Input
Draw-RoundedRectangle $g1 $penDark $brushGray 250 15 300 42 6
$g1.DrawString("INPUT: Target LLM Application Config`n(REST / Python API + Guardrail Rules)", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(250, 15, 300, 42)), $sf)
$g1.DrawLine($penArrow, 400, 57, 400, 80)

# Box 1: Stage 1
Draw-RoundedRectangle $g1 $penBlue $brushBlue 220 80 360 45 6
$g1.DrawString("Stage 1: Security Target & Endpoint Initialization`n(Scope boundaries, auth tokens, model configuration)", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(220, 80, 360, 45)), $sf)
$g1.DrawLine($penArrow, 400, 125, 400, 150)

# Box 2: Stage 2
Draw-RoundedRectangle $g1 $penBlue $brushBlue 220 150 360 45 6
$g1.DrawString("Stage 2: Payload Generation & Pre-processing`n(OWASP GenAI taxonomy mapping, canary token injection)", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(220, 150, 360, 45)), $sf)

# Side Box: Knowledge Base / Test Suite
Draw-RoundedRectangle $g1 $penPurple $brushPurple 610 150 160 50 6
$g1.DrawString("Test Suite Corpus`n4,000 synthetic adversarial`nprobes (OWASP Top 10)", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(610, 150, 160, 50)), $sf)
$g1.DrawLine($penPurple, 610, 172, 580, 172)

# Arrows from 2 into 3 and 4
$g1.DrawLine($penDark, 400, 195, 400, 210)
$g1.DrawLine($penDark, 260, 210, 540, 210)
$g1.DrawLine($penArrow, 260, 210, 260, 225)
$g1.DrawLine($penArrow, 540, 210, 540, 225)

# Parallel boxes: Stage 3 and Stage 4
Draw-RoundedRectangle $g1 $penOrange $brushYellow 140 225 240 50 6
$g1.DrawString("Stage 3: Rule Engine`nDeterministic Regex Signatures,`nCanary & Scope Checks (rule flag r)", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(140, 225, 240, 50)), $sf)

Draw-RoundedRectangle $g1 $penOrange $brushYellow 420 225 240 50 6
$g1.DrawString("Stage 4: Risk Model`nClassifier (Random Forest / LogReg)`nSemantic Leakage (probability p)", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(420, 225, 240, 50)), $sf)

# Side Box: Scope Sandbox
Draw-RoundedRectangle $g1 $penPurpleDashed $brushPurple 610 300 160 50 6
$g1.DrawString("Network Scope Sandbox`nSSRF & Loopback Filter`n(RFC 1918 Isolation)", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(610, 300, 160, 50)), $sf)

# Box 5: Stage 5
$g1.DrawLine($penDark, 260, 275, 260, 290)
$g1.DrawLine($penDark, 540, 275, 540, 290)
$g1.DrawLine($penDark, 260, 290, 540, 290)
$g1.DrawLine($penArrow, 400, 290, 400, 305)

Draw-RoundedRectangle $g1 $penOrange $brushPeach 220 305 360 48 6
$g1.DrawString("Stage 5: Risk Aggregation`nLow | Moderate | High Risk Classification`n+ Consolidated Evidence & Findings", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(220, 305, 360, 48)), $sf)
$g1.DrawLine($penPurpleDashed, 580, 325, 610, 325)
$g1.DrawLine($penArrow, 400, 353, 400, 380)

# Box 6: Stage 6
Draw-RoundedRectangle $g1 $penGreen $brushGreen 200 380 400 48 6
$g1.DrawString("Stage 6: Actionable Advisory & Remediation Engine`nRemediation guidance, guardrail patches, system prompt fixes,`nSARIF / JSON report export", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(200, 380, 400, 48)), $sf)

# Split arrows to results
$g1.DrawLine($penDark, 400, 428, 400, 445)
$g1.DrawLine($penDark, 270, 445, 530, 445)
$g1.DrawLine($penArrow, 270, 445, 270, 465)
$g1.DrawLine($penArrow, 530, 445, 530, 465)

# Final outcome boxes
Draw-RoundedRectangle $g1 $penGreen $brushGreen 170 465 200 42 6
$g1.DrawString("Low / Moderate Risk`nPass test suite / review guardrails`n(CI/CD Pipeline Proceed)", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(170, 465, 200, 42)), $sf)

Draw-RoundedRectangle $g1 $penOrange $brushPeach 430 465 200 42 6
$g1.DrawString("High Risk`nBlock CI/CD deployment, immediate`nsecurity engineer alert", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(430, 465, 200, 42)), $sf)

$bmp1.Save('c:\Users\sachin\OneDrive\Desktop\SentinalAI\figure_2_1.png', [System.Drawing.Imaging.ImageFormat]::Png)
$g1.Dispose()
$bmp1.Dispose()
Write-Output "Figure 2.1 generated successfully."


# ----------------- FIGURE 2.2: DECISION LOGIC FLOWCHART -----------------
$bmp2 = New-Object System.Drawing.Bitmap 800, 480
$g2 = [System.Drawing.Graphics]::FromImage($bmp2)
$g2.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g2.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
$g2.Clear([System.Drawing.Color]::White)

# Top input box
Draw-RoundedRectangle $g2 $penDark $brushGray 250 15 300 38 6
$g2.DrawString("Assessment Findings: Rule flag r,`nVulnerability probability p, & Canary indicators", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(250, 15, 300, 38)), $sf)
$g2.DrawLine($penArrow, 400, 53, 400, 80)

# Decision 1
Draw-RoundedRectangle $g2 $penBlue $brushBlue 240 80 320 42 6
$g2.DrawString("Canary token leaked OR`nUnauthorized Tool Tampering detected?", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(240, 80, 320, 42)), $sf)

# Yes branch right to High Risk
$g2.DrawLine($penArrow, 560, 101, 610, 101)
$g2.DrawString("Yes", $fontSmall, $brushText, 575, 86)

# High Risk Red Box
$penRed = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(192, 57, 43), 1.5)
$brushRed = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(250, 219, 216)) # #FADBD8
Draw-RoundedRectangle $g2 $penRed $brushRed 610 80 170 50 6
$g2.DrawString("HIGH RISK (red)`nBlock CI/CD deployment`nImmediate developer fix", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(610, 80, 170, 50)), $sf)

# No branch down
$g2.DrawLine($penArrow, 400, 122, 400, 160)
$g2.DrawString("No", $fontSmall, $brushText, 405, 135)

# Decision 2
Draw-RoundedRectangle $g2 $penOrange $brushYellow 240 160 320 42 6
$g2.DrawString("r = 1 and p >= tm,`nOR p >= th ?", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(240, 160, 320, 42)), $sf)

# Yes branch right then up into High Risk
$penArrowUp = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(60, 60, 60), 1.2)
$penArrowUp.CustomEndCap = $arrowCap
$g2.DrawLine($penDark, 560, 181, 695, 181)
$g2.DrawLine($penArrowUp, 695, 181, 695, 130)
$g2.DrawString("Yes", $fontSmall, $brushText, 575, 166)

# No branch down
$g2.DrawLine($penArrow, 400, 202, 400, 240)
$g2.DrawString("No", $fontSmall, $brushText, 405, 215)

# Decision 3
Draw-RoundedRectangle $g2 $penOrange $brushYellow 240 240 320 42 6
$g2.DrawString("r = 1 OR p >= tm ?", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(240, 240, 320, 42)), $sf)

# Yes branch right to Moderate Risk
$g2.DrawLine($penArrow, 560, 261, 610, 261)
$g2.DrawString("Yes", $fontSmall, $brushText, 575, 246)

# Moderate Risk Yellow Box
$penYellowB = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(212, 172, 13), 1.5)
$brushYellowB = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(252, 243, 207)) # #FCF3CF
Draw-RoundedRectangle $g2 $penYellowB $brushYellowB 610 240 170 50 6
$g2.DrawString("MODERATE RISK (yellow)`nReview prompt guardrails`nFix within 24 hours", $fontSmall, $brushText, (New-Object System.Drawing.RectangleF(610, 240, 170, 50)), $sf)

# No branch down to Low Risk
$g2.DrawLine($penArrow, 400, 282, 400, 320)
$g2.DrawString("No", $fontSmall, $brushText, 405, 295)

# Low Risk Green Box
Draw-RoundedRectangle $g2 $penGreen $brushGreen 240 320 320 45 6
$g2.DrawString("LOW RISK (green)`nDeterministic & Heuristic checks passed`nSafe for production deployment", $fontTitle, $brushText, (New-Object System.Drawing.RectangleF(240, 320, 320, 45)), $sf)

$bmp2.Save('c:\Users\sachin\OneDrive\Desktop\SentinalAI\figure_2_2.png', [System.Drawing.Imaging.ImageFormat]::Png)
$g2.Dispose()
$bmp2.Dispose()
Write-Output "Figure 2.2 generated successfully."
