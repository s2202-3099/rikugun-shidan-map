# 版の表示：v1.<コミット数>（日本時間の日付）。地図とExcelに書き込む
# コミット数は、プルリクエストのマージで出来るマージコミットを数えない（数えると、マージするたびに docs/ の版と食い違う）
# - 元データやスクリプトに未コミットの変更があるとき：これから作るコミットの版（コミット数+1、今日の日付）
# - 変更がないとき（コミット済みの状態から作り直すだけのとき）：今のコミットの版（コミット数、そのコミットの日付）
#   こうしておくと、何も変えずに作り直しても docs/ に差分が出ない
import subprocess, datetime, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JST=datetime.timezone(datetime.timedelta(hours=9))
def git(*a):
    return subprocess.check_output(['git',*a],cwd=ROOT,text=True).strip()
def version():
    try:
        n=int(git('rev-list','--count','--no-merges','HEAD'))
        # docs/ は作られる側なので数えない
        dirty=any(not l[3:].startswith('docs/') for l in git('status','--porcelain','--untracked-files=no').splitlines())
        if dirty:
            n+=1; d=datetime.datetime.now(JST)
        else:
            d=datetime.datetime.fromtimestamp(int(git('log','-1','--format=%ct')),JST)
    except Exception:
        n=0; d=datetime.datetime.now(JST)
    return f'v1.{n}（{d.strftime("%Y-%m-%d")}）'
