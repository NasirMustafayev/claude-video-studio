# 1. Mühitin quraşdırılması

Bu bələdçi sıfırdan başlayır: təmiz kompüterə Claude Code-u quraşdırırsınız, studiyanı klonlayırsınız və ilk videonu montaj edirsiniz. Bütün addımlar macOS üçün yazılıb. Linux və Windows (WSL) üçün fərqlər ayrıca qeyd olunub.

## 1.1 Claude Code

Claude Code iki formada işləyir:

- **Terminal (CLI)**:

  ```bash
  curl -fsSL https://claude.ai/install.sh | bash
  ```

  və ya Node.js varsa:

  ```bash
  npm install -g @anthropic-ai/claude-code
  ```

- **Claude desktop tətbiqi**: tətbiqi açın və **Code** bölməsində layihə qovluğunu seçin.

İlk dəfə `claude` əmrini işlədəndə hesabınıza daxil olmağınız istənəcək (Pro / Max abunəsi və ya API açarı lazımdır). Yoxlamaq üçün:

```bash
claude --version
```

> Video montajı uzun işdir: bir video üçün çoxlu alət çağırışı və token sərf olunur. Max abunəsi daha rahatdır.

## 1.2 Əsas alətlər

| Alət | Nə üçün | macOS | Linux |
|---|---|---|---|
| Git | repo klonlamaq | `xcode-select --install` | `sudo apt install git` |
| FFmpeg | kəsmə, render, səs | `brew install ffmpeg` | `sudo apt install ffmpeg` |
| Python 3.10–3.14 | skriptlər | `brew install python@3.12` | `sudo apt install python3 python3-venv` |
| Node.js 18+ | Remotion render | `brew install node` | `sudo apt install nodejs npm` |

Homebrew yoxdursa, əvvəlcə onu quraşdırın: <https://brew.sh>.

FFmpeg, Python və ya Node.js olmasa da narahat olmayın: `style-copy` quraşdırıcısı (1.4) onların şəxsi nüsxəsini `~/.style-copy/` qovluğuna özü yükləyir. Bunun üçün admin parolu lazım deyil.

## 1.3 Studiyanı klonlamaq və quraşdırmaq

```bash
git clone https://github.com/NasirMustafayev/claude-video-studio.git
```

```bash
cd claude-video-studio
```

```bash
sh install.sh
```

`install.sh` bunları edir:

1. `agents/*.md` fayllarını `.claude/agents/` qovluğuna köçürür. Claude Code sub-agentləri buradan tanıyır.
2. `skills/style-copy` qovluğunu `.claude/skills/style-copy` qovluğuna köçürür.
3. Boş iş qovluqlarını yaradır: `input`, `references`, `research`, `plan`, `review`, `output`, `work`, `assets`.
4. `setup.sh` ilə ehtiyat alətləri quraşdırır: FFmpeg, faster-whisper, scenedetect, yt-dlp.
5. `style-copy` quraşdırıcısını `--check` rejimində işlədir və nəyin çatışmadığını göstərir.

## 1.4 style-copy mühərriki

`style-copy` studiyanın əsas mühərrikidir. Nümunəni yükləyir, analiz edir, transkripsiya edir, insanı fondan ayırır, render edir və QA yoxlaması aparır.

```bash
sh .claude/skills/style-copy/scripts/bootstrap.sh --check
```

```bash
sh .claude/skills/style-copy/scripts/bootstrap.sh --yes
```

Bu əmr `~/.style-copy/` qovluğuna bunları yükləyir: Python venv, FFmpeg, Node.js, Remotion, Whisper modeli və Robust Video Matting (cutout) modeli. Bir neçə GB yer tutur. `CLAUDE.md` bu quraşdırmanı əvvəlcədən təsdiqləyir, ona görə də Direktor ilk işə salınanda bunu özü də edə bilər.

Bundan sonra bütün `ffmpeg`, `npx` və skript əmrləri runner vasitəsilə işləyir:

```bash
~/.style-copy/venv/bin/python .claude/skills/style-copy/scripts/run.py ffmpeg -version
```

Windows PowerShell-də:

```
& ".claude\skills\style-copy\scripts\bootstrap.cmd" --yes
```

## 1.5 (İstəyə bağlı) whisper.cpp: Azərbaycan dili üçün daha dəqiq transkripsiya

`faster-whisper` işləyir, amma Azərbaycan dilində `large-v3-turbo` modeli ilə `whisper.cpp` daha dəqiq söz vaxtları verir:

```bash
brew install whisper-cpp
```

```bash
mkdir -p ~/.cache/whisper && curl -L -o ~/.cache/whisper/ggml-large-v3-turbo.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo.bin
```

İstifadə nümunəsi (söz-söz vaxtlarla):

```bash
whisper-cli -m ~/.cache/whisper/ggml-large-v3-turbo.bin -l az -ml 1 -sow -ojf -f work/voice.wav
```

## 1.6 (İstəyə bağlı) əlavə skill-lər

Claude Code skill-ləri `.claude/skills/<ad>/SKILL.md` formatındadır. Studiyaya öz skill-lərinizi əlavə edə bilərsiniz, məsələn brend dizayn sisteminizi (rənglər, şriftlər, örtük şablonları). Onu `skills/<ad>/` qovluğuna qoyun, `install.sh` əmrini təkrar işlədin və `CLAUDE.md`-dəki "What is already in this folder" cədvəlinə bir sətir əlavə edin.

## 1.7 Yoxlama

```bash
claude
```

Claude Code-da bunu yazın:

```
/agents
```

Siyahıda 4 agent görünməlidir: `video-researcher`, `video-designer`, `video-worker`, `video-reviewer`. Sonra yazın:

```
Run Step 0 and step 1 of the pipeline: check the toolbox and write plan/toolbox.md
```

Direktor bütün alətləri yoxlayacaq və `plan/toolbox.md` faylını yazacaq: hər alət, onun yolu, əmri və işləyib-işləmədiyi. Bu fayl hazırdırsa, mühit hazırdır.

## 1.8 İlk video

1. Xam videonu `input/` qovluğuna qoyun.
2. Bəyəndiyiniz Reels / TikTok linklərini `references/links.txt` faylına yazın (hər sətirdə bir link) və ya video fayllarını `references/` qovluğuna qoyun.
3. İstəsəniz, arzularınızı `references/notes.md` faylına yazın (nümunə: [examples/notes.md](../examples/notes.md)).
4. Claude Code-da yazın: `edit the new video`.

Nəticə `output/<ad>_v1.mp4` olacaq, hesabat isə `review/round_1.md` faylında. Ətraflı: [04-is-axini.md](04-is-axini.md).

> **4K video?** Əvvəlcə 1440×2560 SDR proxy hazırlayın. Analiz və cutout dəfələrlə sürətli olur. Bax: [05-tecrube.md](05-tecrube.md).
