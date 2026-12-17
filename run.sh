#!/bin/bash
# Siteyi yerelde çalıştırır: http://localhost:8765
cd "$(dirname "$0")" && python3 build.py && echo "Açılıyor: http://localhost:8765" && python3 -m http.server 8765
