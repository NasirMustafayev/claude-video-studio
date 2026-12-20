# Claude Video Studio

**Claude Code ilə 4 sub-agentli avtomatik video montaj studiyası.**

Siz `input/` qovluğuna xam video atırsınız, `references/` qovluğuna bəyəndiyiniz Reels / TikTok / Shorts nümunələrini qoyursunuz. Claude isə **Direktor** rolunda dörd köməkçi agenti (sub-agent) işə salır: tədqiqatçı, dizayner, montajçı və yoxlayıcı. Bu dörd agent videonu nümunələrin üslubunda montaj edir, özü yoxlayır, səhvləri düzəldir və hazır videonu, örtük şəklini və paylaşım mətnini `output/` qovluğuna qoyur.

```mermaid
flowchart LR
    A[input/ xam video] --> R
    B[references/ nümunələr] --> R
    R[1. video-researcher<br/>analiz + üslub profili] --> D[2. video-designer<br/>montaj planı]
    D --> W[3. video-worker<br/>render]
    W --> V[4. video-reviewer<br/>bal: 100-dən]
    V -- "bal < 85: [plan] düzəlişi" --> D
    V -- "bal < 85: [execution] düzəlişi" --> W
    V -- "bal ≥ 85 və ya 4 raund" --> O[output/<br/>final.mp4 + thumb + post.md]
```

## Nə edir

- Xam videonu transkripsiya edir (Azərbaycan, türk, rus, ingilis dilləri), səssiz yerləri, təkrarları və pəltəkləmələri kəsir.
- Nümunə videoları kadr-kadr analiz edir: kəsiklərin tezliyi, zoom, keçidlər, yazı animasiyası, rənglər, musiqi ritmi.
- İnsanı fondan ayırır (person cutout), yazını başın arxasına qoyur, motion graphics və altyazı əlavə edir.
- Səsi −14 LUFS-a gətirir, H.264 / 1080×1920 / 30 fps formatında render edir.
- Hər raunddan sonra videoya 100 baldan qiymət verir. Bal 85-dən aşağıdırsa, dəqiq düzəliş siyahısı yazır və video yenidən qurulur (ən çox 4 raund).
- Heç nəyi heç yerə yükləmir və ya paylaşmır. Hər şey sizin kompüterinizdə qalır.

## Sürətli başlanğıc

```bash
git clone https://github.com/NasirMustafayev/claude-video-studio.git
cd claude-video-studio
sh install.sh
claude
```

Sonra Claude Code-a belə yazın:

```
edit the new video
```

və ya Azərbaycanca: `input-dakı yeni videonu montaj et`.

Ətraflı quraşdırma: [docs/01-qurasdirma.md](docs/01-qurasdirma.md).

## Sənədlər

| # | Sənəd | Mövzu |
|---|---|---|
| 1 | [Mühitin quraşdırılması](docs/01-qurasdirma.md) | Claude Code, FFmpeg, Python, style-copy, Whisper, Remotion |
| 2 | [CLAUDE.md izahı](docs/02-claude-md.md) | Direktorun "konstitusiyası": hər bölmə nə edir, özünüzə necə uyğunlaşdırmaq olar |
| 3 | [Sub-agentlər](docs/03-sub-agentler.md) | Sub-agent nədir, fayl formatı, 4 agentin hər biri, öz agentinizi yaratmaq |
| 4 | [İş axını](docs/04-is-axini.md) | Pipeline addım-addım, əmrlər, raundlar, bal sistemi, nəticələr |
| 5 | [Təcrübədən dərslər](docs/05-tecrube.md) | Real layihələrdə öyrəndiklərimiz: 4K proxy, cutout, kəsiklər, SFX lisenziyası |
| 6 | [Problemlərin həlli](docs/06-problemler.md) | Tez-tez rast gəlinən xətalar və həlləri |

## Qovluq strukturu

```
claude-video-studio/
├── CLAUDE.md               ← Direktorun təlimatı (Claude hər sessiyada oxuyur)
├── install.sh              ← bir dəfəlik quraşdırma (agentləri .claude/-a köçürür)
├── setup.sh                ← FFmpeg, faster-whisper, scenedetect, yt-dlp
├── agents/                 ← 4 sub-agentin master nüsxəsi
│   ├── video-researcher.md
│   ├── video-designer.md
│   ├── video-worker.md
│   └── video-reviewer.md
├── skills/style-copy/      ← əsas mühərrik: analiz, cutout, render, QA
├── tools/                  ← ehtiyat alətlər (transcribe.py, make_ass.py)
├── references/             ← nümunə videolar, links.txt, notes.md
├── input/                  ← xam videolarınız (agentlər heç vaxt dəyişmir)
├── research/               ← tədqiqatçının nəticələri
├── plan/                   ← montaj planı, decisions.md
├── review/                 ← round_<N>.md yoxlama hesabatları
├── output/                 ← hazır videolar, örtük, post mətni
├── work/                   ← müvəqqəti fayllar
└── assets/                 ← musiqi, şriftlər
```

`install.sh` işləyəndən sonra `.claude/agents/` və `.claude/skills/` qovluqları yaranır. Claude Code agentləri və skill-ləri oradan oxuyur. `agents/` qovluğu master nüsxədir: agentləri orada dəyişin, sonra `sh install.sh` əmrini təkrar işlədin.

## Əsas qaydalar (CLAUDE.md-dən)

- `input/` və orijinal nümunələr heç vaxt dəyişdirilmir və silinmir.
- Nümunələr yalnız üslub öyrənmək üçündür: onların görüntüsü, musiqisi və mətni nəticəyə daxil edilmir.
- Musiqi yalnız müəllif hüququndan azad (royalty-free) olmalıdır.
- Çıxış: H.264 + AAC, yuv420p, +faststart, 30 fps, 1080×1920. Qaralamalar `veryfast`, final `slow` preset ilə render olunur.
- Səs: −14 LUFS, true peak ≤ −1 dB.
- Altyazılar danışılan dildə videoya yazılır. Söz-söhbət yenidən yazılmır, yalnız boş yerlər və təkrarlar kəsilir.
- Heç nə heç yerə yüklənmir və paylaşılmır.

## Tələblər

- macOS, Linux və ya Windows (WSL / Git Bash)
- [Claude Code](https://docs.claude.com/en/docs/claude-code) (CLI və ya Claude desktop tətbiqinin Code bölməsi) və Claude Pro / Max abunəsi və ya API açarı
- 10 GB boş disk yeri (alətlər və modellər üçün)
- FFmpeg, Python 3.10–3.14, Node.js: bunlar olmasa, `style-copy` quraşdırıcısı özü yükləyir

## Lisenziya

MIT, bax: [LICENSE](LICENSE). Kənar alətlərin lisenziyaları: [skills/style-copy/THIRD_PARTY.md](skills/style-copy/THIRD_PARTY.md). Remotion yalnız fərdi istifadəçilər və 3 nəfərə qədər işçisi olan şirkətlər üçün pulsuzdur.
