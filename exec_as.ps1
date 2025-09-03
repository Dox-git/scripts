$username = "humanise.local\pentest"
$password = ConvertTo-SecureString "HUM!pt2025#@" -AsPlainText -Force
$credential = New-Object System.Management.Automation.PSCredential($username, $password)
Start-Process -FilePath "C:\Users\Pentest\Pentest\agent.adp.exe" -Credential $credential
