#!/data/data/com.termux/files/usr/bin/bash

echo "====================================================="
echo "[Anti-Gravity] FVFS 映像再生"
echo "====================================================="

# 前回の現場モニターサーバーのみをリセット
su -c 'pkill -9 -f android_server.py' 2>/dev/null
sleep 1

# 【証拠隠滅】起動のたびに前回のキャッシュ（再生履歴MP4）を全消去してクリーンにする
su -c 'rm -rf /sdcard/Download/project_anti/viewer/cache/* 2>/dev/null'

# サーバーを起動（ポート8002）
echo "サーバーを起動しています..."
su -c 'cd /sdcard/Download/project_anti && export PATH=/data/data/com.termux/files/usr/bin:$PATH && nohup python android_server.py 8002 > /dev/null 2>&1 &'
sleep 3

# 横画面・フルスクリーン（URLバーなし）のWebAPKを起動
echo "fvfsメディアプレイヤーを起動します..."
am start -n org.chromium.webapk.ab9ae6467c6eb7d4e_v2/org.chromium.webapk.shell_apk.h2o.H2OMainActivity -a android.intent.action.VIEW -d "http://localhost:8002/"

echo "起動完了"
