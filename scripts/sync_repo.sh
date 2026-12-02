#!/bin/sh
# 作業フォルダの最新をリポジトリの作業ツリーへ写す
R=/home/claude/rikugun-shidan-map
cp /home/claude/work/site/* $R/docs/
cp /home/claude/work/template.html $R/template/
for f in /home/claude/data/*; do case "$f" in *.bak*|*oob_dump.txt) ;; *) cp "$f" $R/data/ ;; esac; done
cp /home/claude/scripts/*.py /home/claude/scripts/*.sh $R/scripts/
