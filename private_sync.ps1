# ============================================================
#  私人檔案同步（.env、歌詞、音樂、進度檔、本機遊樂園）
#  程式碼走公開 repo（git pull / git push）；這些不公開的檔案走私人 repo。
#  私人檔案用專案內的 .git-private 管理，和公開 repo 互不干擾。
#
#  用法（在專案資料夾執行）：
#    第一次在新電腦：  .\private_sync.ps1 setup <私人repo網址>
#    抓最新私人檔案：  .\private_sync.ps1 pull
#    上傳私人檔案：    .\private_sync.ps1 push
#    看哪些有變動：    .\private_sync.ps1 status
# ============================================================
param(
    [Parameter(Position = 0)][ValidateSet("setup", "pull", "push", "status", "init")][string]$Action = "status",
    [Parameter(Position = 1)][string]$Url = ""
)

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
Set-Location $Root
$GitDir = Join-Path $Root ".git-private"

# 要同步的私人檔案與資料夾（新增私人檔案時加在這裡）
$PrivatePaths = @(
    ".env",
    "user_progress.json",
    "data/lyrics_data.py",
    "data/guide_clips",
    "data/music_clips",
    "index.html",
    "arcade.html",
    "arcade_data.js",
    "arcade_data.json",
    "build_arcade_data.py",
    "generate_arcade_html.py",
    "開啟日語遊樂園.bat",
    "combined_audio.wav",
    "intro.wav",
    "kore_animated_lesson.mp4",
    "kore_kudasai_lesson.mp4",
    "test_font.png",
    "test_guide.mp3",
    "test_voice.mp3"
)

function G { git --git-dir="$GitDir" --work-tree="$Root" @args; if ($LASTEXITCODE -ne 0) { throw "git $args 失敗（代碼 $LASTEXITCODE）" } }

function Initialize-Config {
    G config status.showUntrackedFiles no
    G config core.quotepath false
    G config core.autocrlf false   # 私人檔案原封不動保存，不轉換換行符號
    G config remote.origin.fetch "+refs/heads/*:refs/remotes/origin/*"
}

switch ($Action) {
    "init" {
        # 只在原本那台電腦做一次：建立 .git-private 並設定私人 repo 網址
        if (-not $Url) { throw "請提供私人 repo 網址，例如：.\private_sync.ps1 init https://github.com/帳號/japanese-learning-private.git" }
        if (Test-Path $GitDir) { throw ".git-private 已存在，不需要再 init" }
        git init --bare --initial-branch=main "$GitDir" | Out-Null
        G remote add origin $Url
        Initialize-Config
        Write-Host "已建立 .git-private，接著執行：.\private_sync.ps1 push"
    }
    "setup" {
        # 新電腦第一次：從私人 repo 取回所有私人檔案
        if (-not $Url) { throw "請提供私人 repo 網址，例如：.\private_sync.ps1 setup https://github.com/帳號/japanese-learning-private.git" }
        if (Test-Path $GitDir) { throw ".git-private 已存在，請改用：.\private_sync.ps1 pull" }
        git clone --bare $Url "$GitDir"
        if ($LASTEXITCODE -ne 0) { throw "複製私人 repo 失敗，請確認網址與 GitHub 登入" }
        Initialize-Config
        G fetch origin
        G checkout -f main
        Write-Host "[OK] 私人檔案已還原（.env、歌詞、音樂、進度檔、遊樂園）"
    }
    "pull" {
        G fetch origin
        G checkout -f main
        G reset --hard origin/main
        Write-Host "[OK] 已抓下最新的私人檔案"
    }
    "push" {
        $existing = $PrivatePaths | Where-Object { Test-Path -LiteralPath (Join-Path $Root $_) }
        G add -f -A -- @existing
        $changes = git --git-dir="$GitDir" --work-tree="$Root" status --porcelain
        if ($changes) {
            G commit -q -m ("同步私人檔案 " + (Get-Date -Format "yyyy-MM-dd HH:mm") + " @ " + $env:COMPUTERNAME)
        }
        G push -u origin main
        Write-Host "[OK] 私人檔案已上傳"
    }
    "status" {
        if (-not (Test-Path $GitDir)) { Write-Host "尚未設定。新電腦請執行：.\private_sync.ps1 setup <私人repo網址>"; break }
        G status --short -- @PrivatePaths
    }
}
