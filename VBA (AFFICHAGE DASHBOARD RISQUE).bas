Sub LoadRiskScore()

    Dim rs As Object
    Set rs = CreateObject("ADODB.Recordset")

    rs.Open "SELECT risk_score, status FROM logistique.ueba_scores ORDER BY id DESC LIMIT 1", conn

    If Not rs.EOF Then
        Sheets("Dashboard").Range("B10").Value = rs("risk_score")
        Sheets("Dashboard").Range("B11").Value = rs("status")
    End If

    rs.Close

End Sub