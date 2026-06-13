#!/data/data/com.termux/files/usr/bin/bash

echo "====================================================="
echo "[Anti-Gravity] 多言語化案内ツール"
echo "====================================================="

su -c 'pkill -f "python server.py 8000"' 2>/dev/null
sleep 1

echo "サーバーを起動しています..."
su -c 'cd /sdcard/Download/多言語化案内ツール && export PATH=/data/data/com.termux/files/usr/bin:$PATH && nohup python server.py 8000 > /dev/null 2>&1 &'
sleep 3

echo "多言語化案内ツールを起動します..."
am start -n org.chromium.webapk.a90bd93375202b737_v2/org.chromium.webapk.shell_apk.h2o.H2OMainActivity -a android.intent.action.VIEW -d "http://127.0.0.1:8000/"

echo "起動完了"
