[app]
title = 答题助手
package.name = quizapp
package.domain = org.quizapp
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf
version = 1.0.0
requirements = python3,kivy==2.3.0,kivymd==1.2.0,openpyxl,requests,reportlab,python-docx,pillow
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# --- Android 构建参数（API 33 方案）---
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.build_tools_version = 33.0.2
android.archs = arm64-v8a
android.entrypoint = org.kivy.android.PythonActivity
android.accept_sdk_license = True

# 关键：禁止 Buildozer 自动升级 SDK 组件
# 避免它去请求有问题的 38.0.0rc1 预发布包
android.skip_update = True

# --- 其他 ---
p4a.branch = master
build.dir = .buildozer

[buildozer]
log_level = 2
warn_on_root = 1
