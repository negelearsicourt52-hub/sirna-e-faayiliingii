@echo off
:: Guyyaa har'aa fiduudhaan folder backup uumuu
set BACKUP_DIR=C:\MMANA_Backup\%DATE:~10,4%-%DATE:~4,2%-%DATE:~7,2%
mkdir "%BACKUP_DIR%"

:: Database (db.sqlite3) kopshuu
copy C:\Users\Admin\Videos\FDMS2\fdms_project\db.sqlite3 "%BACKUP_DIR%\"

:: Faayiloota Media (Faayiloota ol-fe'aman hunda) kopshuu
xcopy /E /I C:\Users\Admin\Videos\FDMS2\fdms_project\media "%BACKUP_DIR%\media"

echo Backup-ni milkaa'inaan xumurameera!
pause
