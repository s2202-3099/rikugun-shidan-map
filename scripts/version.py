# 版の表示：v1.<コミット数+1>（日本時間の日付）。ビルドした時点のものを地図とExcelに書き込む
import subprocess, datetime, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def version():
    try: n=int(subprocess.check_output(['git','rev-list','--count','HEAD'],cwd=ROOT).strip())+1
    except Exception: n=0
    d=(datetime.datetime.utcnow()+datetime.timedelta(hours=9)).strftime('%Y-%m-%d')
    return f'v1.{n}（{d}）'
