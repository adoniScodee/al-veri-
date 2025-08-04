#!/bin/bash
if ! command -v python3 &> /dev/null; then
    echo "Python3 yüklü değil. https://www.python.org/downloads/ adresinden kurun."
    exit 1
fi

if ! command -v pip3 &> /dev/null; then
    echo "pip3 yüklü değil. Lütfen kurun."
    exit 1
fi

if [ ! -f "app.py" ]; then
    echo "app.py bulunamadı! Proje klasöründe olduğunuzdan emin olun."
    exit 1
fi

echo "Sanal ortam oluşturuluyor..."
python3 -m venv venv

echo "Sanal ortam aktif ediliyor..."
source venv/bin/activate

echo "pip güncelleniyor ve Flask kuruluyor..."
pip install --upgrade pip
pip install flask

echo "Uygulama başlatılıyor..."
python3 app.py