# 6. Problemlərin həlli

| Simptom | Səbəb | Həll |
|---|---|---|
| `/agents` siyahısında agentlər yoxdur | `.claude/agents/` boşdur və ya sessiya köhnədir | `sh install.sh` işlədin, sonra Claude Code-u yenidən başladın |
| Direktor agentləri çağırmır, işi özü görür | Sub-agentlər sessiyada yüklənməyib | Normaldır: `CLAUDE.md` belə halda təlimatları eyni ardıcıllıqla özü icra etməyi deyir. Yenidən başladın |
| `ffmpeg: command not found` | Sistemdə FFmpeg yoxdur | Əmri `run.py` vasitəsilə işlədin və ya `bootstrap.sh --yes` |
| `bootstrap.sh` Python tapmır | Python 3.10–3.14 yoxdur | Skript özü şəxsi Python yükləyir. İnternet bağlantısını yoxlayın |
| Nümunə yüklənmir | Platforma bloklayır və ya giriş tələb olunur | Videonu özünüz yükləyib `references/` qovluğuna qoyun |
| Transkripsiyada Azərbaycan sözləri səhvdir | Kiçik model və ya dil avtomatik təyin olunub | `--lang az` və `large-v3-turbo` (whisper.cpp) istifadə edin |
| Videonun sonunda görüntü donur | Uzun alpha WebM-də seek xətası | Cutout-u hər kəsik üçün ayrı fayla bölün ([5.3](05-tecrube.md)) |
| Başın ətrafında ağ ləkələr | RVM-in aşağı downsample nisbəti | Clean plate ilə fərq açarı ([5.4](05-tecrube.md)) |
| Cutout çox yavaşdır | 4K orijinal, CPU | 1440p proxy, 4 paralel hissə |
| Səs çox alçaq və ya yüksəkdir | `loudnorm` bir keçidlə işlədilib | İki keçidli `loudnorm=I=-14:TP=-1:LRA=11` |
| Remotion render xətası `Cannot find module` | `npm install` edilməyib | `run.py npx remotion ...` (runner Node-u tapır), `bootstrap.sh --yes` |
| PIL `GaussianBlur` mode F ilə işləmir | Pillow float şəkilləri bulandırmır | numpy box blur istifadə edin (3 keçid) |
| `xargs: command line too long` (macOS) | Uzun əmr | `for ... &` + `wait` döngüsü |
| Kontekst tez dolur | Böyük loglar və kadrlar Direktorun kontekstinə düşür | İşi sub-agentlərə verin, onlar nəticəni fayla yazsın |
| Video Instagram-da keyfiyyətsiz görünür | Bitrate və ya format | 1080×1920, H.264 High, yuv420p, +faststart, 30 fps |

## Kömək üçün

1. `plan/decisions.md` faylına baxın: hər raundda nə edildiyi orada yazılıb.
2. `plan/toolbox.md` faylına baxın: hansı alətin işləmədiyi orada görünür.
3. Claude-a sadəcə yazın: "Step 1: re-check the toolbox".
