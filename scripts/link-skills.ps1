# Links every skill in this repo into ~/.claude/skills as a junction, so edits
# here are live in Claude Code and `git pull` updates them.
# Dev install only: if you installed the plugin, don't also run this, or every skill loads twice.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
$dest = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null

Get-ChildItem -Path (Join-Path $repo 'skills') -Recurse -Filter SKILL.md | ForEach-Object {
    $src = $_.Directory.FullName
    $target = Join-Path $dest $_.Directory.Name
    $existing = Get-Item -LiteralPath $target -Force -ErrorAction SilentlyContinue
    if ($existing -and -not $existing.LinkType) {
        # A real folder: maybe a different skill with the same name. Never delete it.
        Write-Warning "skipped $($_.Directory.Name): $target is a real folder, not a link. Move it away and re-run."
        return
    }
    if ($existing) { $existing.Delete() }  # removes only the link, not what it points to
    New-Item -ItemType Junction -Path $target -Target $src | Out-Null
    Write-Host "linked $($_.Directory.Name) -> $src"
}
