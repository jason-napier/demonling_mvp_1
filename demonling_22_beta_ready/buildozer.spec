[app]

# (str) Title of your application
title = Demonling RPG

# (str) Package name
package.name = demonling

# (str) Package domain (unique, reverse DNS style)
package.domain = org.yourcompany

# (str) Source code where the main.py live
source.dir = .

# (str) The main .py file to use as the main entry point for you app
source.main = main.py

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# (comma separated e.g. requirements = sqlite3,kivy)
# If requirements.txt exists, update this field with the packages listed there.
requirements = python3,kivy

# (list) Garden requirements
#garden_requirements = 

# (str) Custom source folders for requirements
# (Separate multiple paths with commas)
#custom_source_folders =

# (list) Permissions
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE

# (int) Android API to use
android.api = 31

# (int) Minimum API your APK will support
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 31

# (str) Android NDK version to use
#android.ndk = 23b

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 1

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) Patterns to include in the APK
# Assets and data folders
source.include_exts = py,png,jpg,kv,atlas,ttf,json,ogg,mp3,txt
# (list) Directories to include (relative to source.dir)
include_dirs = assets,data

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (str) Icon of the application
#icon.filename = %(source.dir)s/icon.png

# (str) Supported architectures
#android.archs = armeabi-v7a, arm64-v8a, x86, x86_64

# (bool) Enable AndroidX support
#android.enable_androidx = 1

# (list) Activities to add for AndroidManifest.xml
#android.manifest.activities =

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Path to a custom Java class that acts as the main activity
#android.activity_class_name = org.kivy.android.PythonActivity

# (list) Android extra src dirs
#android.add_src =

# (list) Android extra Java jars
#android.add_jars =

# (list) Android extra AARs
#android.add_aars =

# (str) Custom Java package
#android.package =

# (str) The format used to package the app for release mode (aab or apk or both)
#android.release_artifact = aab

# (bool) Indicate if the build should include iOS support (optional, experimental)
#ios = False

# (str) Entry point for iOS (only needed if using iOS packaging)
#ios.entrypoint = main.py

# (list) Patterns to exclude from the app
#source.exclude_exts =

# (list) Files to ignore (wildcards supported)
#source.exclude_patterns = *.pyc,*.pyo,*.swp,*.swo,*.bak,*.tmp

# (list) List of Java .jar files to add to the libs folder
#android.add_libs_jar =

# (str) The file where the application log will be written to
#android.logcat =

# (str) Python version to use
#python.version = 3

# (bool) Indicate if the app should be built in debug mode
#debug = 1

# (str) Custom launcher entry point
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Python service entry point
#android.service_entrypoint = org.kivy.android.PythonService

# (str) List of additional requirements for hostpython
#hostpython =

# (str) List of additional requirements for python3
#python3 =

# (str) List of additional requirements for pip
#pip =

# (str) Name of the generated APK
#android.apk_name =

# (str) Name of the generated AAB
#android.aab_name =

# (str) Directory to put the distributable
#dist.dir =

# (list) List of Java classes to add as activities
#android.add_activities =

# (bool) Enable multi-arch APK building (Android only)
#android.multiarch = 1

# (bool) Enable OpenGL ES 2.0 support
#android.opengl_es2 = 1

# (bool) Enable OpenGL ES 3.0 support
#android.opengl_es3 = 1

# (str) Name of the package for the application
package.name = demonling
package.domain = com.yourcompany

# (str) Additional Java classpaths
#android.add_classpath =

# (list) Additional Java permissions
#android.add_permissions =

# (list) Additional Android features
#android.add_features =

# (bool) Use the --private option to build
#private = False

# (str) Path to a custom AndroidManifest.xml
#android.manifest =

# (str) Custom package name
#android.package = com.yourcompany.demonling

# (list) List of assets to be bundled with the app
#android.add_assets = assets,data

# (bool) Enable logcat output
#android.logcat = 1

# (str) Logcat filters to apply
#android.logcat_filters = *

# (bool) Build with NDK debug symbols
#android.ndk_debug = 0

# (bool) Enable Android's New Packaging Tool (AAPT2)
#android.aapt2 = True

# (str) Custom build command
#build.command =

# (str) Custom clean command
#clean.command =

# (str) Custom dist command
#dist.command =

# (str) Custom deploy command
#deploy.command =

# (str) Custom run command
#run.command =

# (str) Custom log command
#log.command =

# (str) Custom install command
#install.command =

# (str) Custom uninstall command
#uninstall.command =

# (str) Custom restart command
#restart.command =

# (bool) Enable verbose output
#verbose = 1

# (list) List of extra source dirs for hostpython
#hostpython.source_dirs =

# (list) List of extra source dirs for python3
#python3.source_dirs =

# (list) List of extra source dirs for pip
#pip.source_dirs =

# (str) Custom requirements.txt file
#requirements.txt = requirements.txt

# (str) List of extra requirements to install with pip
#pip.extra_requirements =

# (bool) Enable pip cache
#pip.cache = 1

# (str) Directory to store pip cache
#pip.cache_dir =

# (bool) Enable pip wheel cache
#pip.wheel_cache = 1

# (str) Directory to store pip wheel cache
#pip.wheel_cache_dir =

# (str) Pip install options
#pip.install_options =

# (str) Python path for pip
#pip.python = python3

# (str) Custom pip index url
#pip.index_url =

# (str) Custom pip extra index url
#pip.extra_index_url =

# (str) Custom pip trusted host
#pip.trusted_host =

# (str) Custom pip requirements file
#pip.requirements_file = requirements.txt

# (str) Custom pip constraints file
#pip.constraints_file =

# (str) Custom pip cache dir
#pip.cache_dir =

# (str) Custom pip log file
#pip.log_file =

# (bool) Enable pip log file
#pip.enable_log_file = 1

# (str) Custom pip log file name
#pip.log_file_name =

# (bool) Enable pip log file overwrite
#pip.log_file_overwrite = 0

# (str) Custom pip log file mode
#pip.log_file_mode =

# (bool) Enable pip log file flush
#pip.log_file_flush = 1

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

# (str) Custom pip log file encoding
#pip.log_file_encoding =

# (str) Custom pip log file errors
#pip.log_file_errors =

# (str) Custom pip log file newline
#pip.log_file_newline =

# (bool) Enable pip log file close
#pip.log_file_close = 1

[buildozer]
# (str) Buildozer log level (0 = error only, 1 = info, 2 = debug (with tracebacks), 3 = full debug including all subprocess output)
log_level = 2

# (str) Path to build artifact storage, absolute or relative, defaults to .buildozer
build_dir = .buildozer

# (str) Path to build output
bin_dir = bin

# (bool) Switch between debug or release mode
#debug = 1

# (str) Buildozer version
#version =

# (bool) Clean buildozer directory before building
clean = 0