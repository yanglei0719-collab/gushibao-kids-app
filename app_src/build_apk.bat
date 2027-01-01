@echo off
REM ============================================================
REM  古诗宝贝 APP 一键构建脚本
REM  产物：app\build\outputs\apk\release\app-release.apk
REM ============================================================
setlocal

set "PROJ=%~dp0"
set "JAVA_HOME=C:\Users\Administrator\.workbuddy\binaries\jdk\jdk-17.0.20.1+1"
set "ANDROID_HOME=C:\Users\Administrator\.workbuddy\binaries\android-sdk"
set "ANDROID_SDK_ROOT=%ANDROID_HOME%"
set "GRADLE=C:\Users\Administrator\.workbuddy\binaries\gradle\gradle-8.7\bin\gradle.bat"
set "PATH=%JAVA_HOME%\bin;%PATH%"

echo [1/4] 环境检查
"%JAVA_HOME%\bin\java.exe" -version
echo    ANDROID_HOME=%ANDROID_HOME%

echo [2/4] 同步最新网页到 assets
if exist "%PROJ%..\古诗宝贝-yl-20260925-v21.html" (
  copy /Y "%PROJ%..\古诗宝贝-yl-20260925-v21.html" "%PROJ%app\src\main\assets\gushibao.html" >nul
  echo    已复制 gushibao.html
)

echo [3/4] 执行 Gradle 构建（首次会下载依赖，较慢）
cd /d "%PROJ%"
call "%GRADLE%" assembleRelease --no-daemon

echo [4/4] 结果
if exist "%PROJ%app\build\outputs\apk\release\app-release.apk" (
  echo    ✅ 构建成功：app\build\outputs\apk\release\app-release.apk
) else (
  echo    ❌ 构建失败，请查看上面的错误信息
)
endlocal
