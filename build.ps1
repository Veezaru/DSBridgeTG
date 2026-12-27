$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
python -c "from PySide6.QtWidgets import QApplication; from PySide6.QtGui import QIcon; app=QApplication([]); assert QIcon('bridge.svg').pixmap(256,256).save('bridge.png')"
if ($LASTEXITCODE) {throw 'Icon error'}
python -m PyInstaller --clean -y --windowed --onefile --name DSBridgeTG --icon bridge.png --add-data 'bridge.svg;.' --hidden-import PySide6.QtSvg app.py
if ($LASTEXITCODE) {throw 'Build failed'}
