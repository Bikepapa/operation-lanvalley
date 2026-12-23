@echo off
setlocal
pushd "%~dp0" || exit /b 1
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $out=Join-Path (Get-Location) 'lanvalley_xxx.pk3'; $expected='879124a2a4cb6fae11c54335bd1c2c56973818d22dbc31a436c57319cb2cdcfa'; $buf=New-Object System.IO.MemoryStream; foreach($n in 1..12){$part=Join-Path (Get-Location) ('part-{0:D2}' -f $n); $bytes=[IO.File]::ReadAllBytes($part); $buf.Write($bytes,0,$bytes.Length)}; $buf.Position=0; if(($buf.Length -ne 27517206) -or ((Get-FileHash -InputStream $buf -Algorithm SHA256).Hash -ne $expected)){throw 'Blocs invalides ou incomplets'}; if(!(Test-Path -LiteralPath $out)){$f=[IO.File]::Open($out,[IO.FileMode]::CreateNew); try{$buf.WriteTo($f)}finally{$f.Dispose()}}; if((Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash -ne $expected){throw 'Fichier existant different. Aucun remplacement.'}; Write-Host 'OK - PK3 verifie. Copier ce fichier dans etmain' $out"
set result=%ERRORLEVEL%
popd
pause
exit /b %result%
