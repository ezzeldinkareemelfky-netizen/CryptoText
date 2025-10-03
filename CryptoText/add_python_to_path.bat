@echo off

:: Remove Python from the system PATH
setx PATH "%PATH:C:\Python39;=%"

echo Python has been removed from the PATH. Please restart your terminal for the changes to take effect.
