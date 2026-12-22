[app]
title = Mini Doom
package.name = minidoom
package.domain = org.minidoom
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3==3.11.5,hostpython3==3.11.5,pygame,numpy
orientation = landscape
fullscreen = 1
android.permissions =
android.api = 33
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a
android.ndk = 25b
p4a.branch = v2024.01.21
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
