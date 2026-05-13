# hello-python

コマンドライン引数で受け取った名前に挨拶を返す、Python の練習用スクリプト。

AI 開発ロードマップ 月1 週1 Day5-7 の成果物として作成。

## Features

- コマンドライン引数で渡した名前に対して挨拶を返す
- 引数が無い場合は使い方を表示して終了する

## Requirements

- Python 3.10 以上(f-string と型ヒントを使用)
- 外部ライブラリは不要(標準ライブラリのみ)

## Installation

````powershell
git clone https://github.com/nishiwaki1975/hello-python.git
cd hello-python
````

## Usage

````powershell
python hello.py <name>
````

### 実行例

````powershell
> python hello.py Yuuki
Hello, Yuuki!
````

引数を省略した場合:

````powershell
> python hello.py
Usage: python hello.py <name>
````

## License

MIT

````

````

---

### 書き方のポイント解説

`hello.py` 規模の README ですが、それでも意識した点がいくつかあります。

| 工夫                                            | 理由                                                                                                                    |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| 冒頭の1行で「何をするか」を端的に書く           | GitHub のリポジトリ一覧で、ここしか目に入らない人もいる                                                                 |
| 「練習用」と明示                                | 規模感を読み手に伝えると期待値のミスマッチが防げる                                                                      |
| `Requirements` で Python 3.10 以上            | f-string や型ヒントが古い Python で動かないため(実際は f-string は 3.6 から、型ヒントは 3.5 から使えるが、安全側に倒す) |
| コードブロックに ` ```powershell ` の言語指定 | GitHub 上でシンタックスハイライトが効く                                                                                 |
| Installation と Usage を分ける                  | 「準備」と「実行」を分離するのが定石                                                                                    |

---

### 確認

ファイルを保存したあと、VS Code の右上にある **プレビューボタン**(分割表示アイコン、もしくは `Ctrl+Shift+V`)で Markdown のプレビューを開けます。これで GitHub 上での見え方に近いものが確認できます。

---

### 余裕があれば: ライセンスについて

「`MIT` って書いたけど LICENSE ファイル無いじゃん」と思った方、鋭いです。

厳密には README に `License: MIT` と書くだけでは法的に弱く、ルート直下に `LICENSE` ファイルを置くのが正式です。ただし今日の本題から外れるので、**Day7 が終わった後の余力タスク**として置いておきます。やる場合は `gh` 経由で簡単に追加できます。

---

README を保存して、プレビューで内容を確認できたら教えてください。次はコミットに進みます。
