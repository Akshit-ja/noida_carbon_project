@echo off
echo.
echo ========================================
echo    RELOADING WITH FIXED CODE
echo ========================================
echo.
echo Changes:
echo   - Fixed API_BASE redeclaration error
echo   - Fixed loadUserProfile safety checks
echo   - Updated cache-busting to v=FIXED2
echo.
echo Opening browser...
start "" "d:\github projects\noida_carbon_project\frontend\public\index-new.html"
echo.
echo ========================================
echo    IMPORTANT: Press Ctrl+Shift+R
echo    to bypass browser cache!
echo ========================================
echo.
echo Then test your features again!
pause
