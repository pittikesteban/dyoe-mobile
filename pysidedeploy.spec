[app]
title = DYOE
project_dir = .
input_file = main.py
project_file =
exec_directory = .
icon =

[python]
python_path =
packages = PySide6,google-genai,requests,numpy,Pillow

[qt]
qml_files =
excluded_qml_plugins = QtCharts,QtQuick3D,QtSensors,QtTest,QtWebEngineCore
modules = Core,Gui,Widgets,Network

[android]
wheel_pyside =
wheel_shiboken =
plugins = platforms_qtforandroid,styles_qfusionstyle,iconengines_qsvgicon,imageformats_qjpeg,imageformats_qpng
ndk_path =
sdk_path =
jars_dir =
local_libs =
permissions = INTERNET,ACCESS_NETWORK_STATE
arch = aarch64
mode = release

[buildozer]
recipe_dir =
jars_dir =
ndk_path =
sdk_path =
local_libs =
arch = aarch64
mode = release
