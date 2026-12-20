# 3. Sub-agentlər

## 3.1 Sub-agent nədir?

Sub-agent əsas Claude-un (Direktorun) işə saldığı ayrıca köməkçidir. Onun:

- **öz kontekst pəncərəsi** var: tədqiqatçının oxuduğu yüzlərlə kadr və transkripsiya Direktorun yaddaşını doldurmur;
- **öz təlimatı** var: hər agent yalnız öz işini bilir və onu yaxşı görür;
- **öz alət icazələri** var: məsələn yoxlayıcı videonu dəyişə bilməz, çünki onun `Edit` aləti yoxdur.

Direktor agenti işə salanda ona qısa tapşırıq və fayl yolları verir. Agent işini bitirib nəticəni fayla yazır və Direktora qısa hesabat qaytarır.

## 3.2 Fayl formatı

Hər agent bir Markdown faylıdır. Layihə səviyyəsində `.claude/agents/<ad>.md`, istifadəçi səviyyəsində (bütün layihələr üçün) `~/.claude/agents/<ad>.md`.

```markdown
---
name: video-reviewer
description: Use after every render. Independently watches the output video ...
tools: Bash, Read, Write, Glob, Grep
model: inherit
---

You are the **Reviewer** — strict, fair, specific. ...
```

| Sahə | Məcburi? | Mənası |
|---|---|---|
| `name` | bəli | Agentin adı: kiçik hərflər və defis |
| `description` | bəli | **Nə vaxt** istifadə olunmalıdır. Direktor agenti bu mətnə baxıb seçir, ona görə "Use after every render" kimi aydın yazın |
| `tools` | xeyr | İcazə verilən alətlər. Yazılmasa, bütün alətlər icazəlidir |
| `model` | xeyr | `sonnet`, `opus`, `haiku` və ya `inherit` (Direktorun modeli) |

`---` xəttindən sonrakı hissə agentin **sistem təlimatıdır**: rolu, nəyi oxumalı, nə etməli, nəticəni hara yazmalı.

Agentləri Claude Code-un içində `/agents` əmri ilə də yaratmaq, görmək və dəyişmək olar.

## 3.3 Studiyanın dörd agenti

### 1. `video-researcher`: Tədqiqatçı

**Fayl:** [agents/video-researcher.md](../agents/video-researcher.md) · **Alətlər:** Bash, Read, Write, Glob, Grep, WebSearch, WebFetch

Videonu heç vaxt redaktə etmir, yalnız başa düşür.

- Xam video: metadata (`ffprobe`), səs, transkripsiya (söz vaxtları ilə), səssiz yerlər, səs səviyyəsi, filler sözlər ("ee", "yəni", "ну"), səhnələr, kadrlar.
- Videonun növünü təyin edir: talking head, tutorial, vlog, podcast və s. Güvən dərəcəsini də yazır.
- Ən güclü hook cümləsini, ən yaxşı və zəif anları timestamp-larla göstərir.
- Hər nümunəni `style-copy` ilə analiz edir: kəsik tezliyi, zoom, keçidlər, altyazı üslubu, rəng, musiqi.
- **Element mix** yazır: hook, altyazı, temp, keçidlər, musiqi, rəng və sonluq üçün hansı nümunənin ən yaxşı olduğunu göstərir.

**Nəticə:** `research/analysis.md`, `research/references.md` (ölçülə bilən qaydalar və yoxlayıcı üçün checklist).

### 2. `video-designer`: Dizayner

**Fayl:** [agents/video-designer.md](../agents/video-designer.md) · **Alətlər:** Read, Write, Glob, Grep, Bash

Yaradıcı rəhbərdir: videonun necə olacağına o qərar verir, amma render etmir.

- Format və uzunluq, ilk 3 saniyənin hook-u, struktur (hook → əsas hissə → nəticə → CTA).
- **Cut list:** saxlanılan hər seqmentin başlanğıcı, sonu və səbəbi. Cümlələr bütöv qalır.
- Altyazı üslubu (şrift, ölçü, rəng, açar söz rəngi, təhlükəsiz zona), zoom-lar, keçidlər, musiqi, rəng, sonluq, örtük kadrı.
- Hər qərarın hansı nümunədən gəldiyini yazır.

**Nəticə:** `plan/edit_plan.md` (insan üçün), `plan/edit_plan.json` (worker üçün), `style-copy/<ad>/analysis/plan.json`.

### 3. `video-worker`: Montajçı

**Fayl:** [agents/video-worker.md](../agents/video-worker.md) · **Alətlər:** Bash, Read, Write, Edit, Glob, Grep

Planı dəqiq icra edir. Plan mümkün deyilsə, ən yaxın variantı edir və dəyişikliyi `plan/decisions.md` faylına yazır.

- Əsas yol: `style-copy` skill-inin `render.py` skripti (Remotion ilə motion graphics, cutout, altyazı).
- Ehtiyat yol: FFmpeg ilə kəsmə → reframe → zoom → birləşdirmə → ASS altyazı → rəng → səs (`loudnorm` −14 LUFS) → H.264 render.
- Təhvildən əvvəl özünü yoxlayır: `ffprobe`, 6 kadr, səs səviyyəsi.
- Build əmrlərini `work/build_v<N>.sh` faylına yazır ki, istənilən raund təkrar işlədilə bilsin.

**Nəticə:** `output/<ad>_v<N>.mp4`.

### 4. `video-reviewer`: Yoxlayıcı

**Fayl:** [agents/video-reviewer.md](../agents/video-reviewer.md) · **Alətlər:** Bash, Read, Write, Glob, Grep (**Edit yoxdur**)

Videonu özü düzəltmir. Feed-i sürüşdürən tamaşaçı kimi və nümunələrlə müqayisə edən redaktor kimi baxır.

- Kadrlar: ilk 5 saniyədə hər saniyə, sonra hər ~3 saniyə. `style-copy` QA-nın müqayisə şəkilləri: solda nümunə, sağda qaralama.
- Səs: LUFS, səssiz yerlər, musiqi ilə nitqin balansı.
- Çıxışı yenidən transkripsiya edir: altyazılar nitqə uyğundurmu, söz ortasında kəsik varmı?

| Sahə | Bal |
|---|---|
| Hook: ilk 3 saniyədə diqqəti tutur | 20 |
| Temp və kəsiklər | 15 |
| Altyazılar: dəqiqlik, vaxt, üslub, təhlükəsiz zona | 15 |
| Nümunə üslubuna uyğunluq | 15 |
| Səs | 10 |
| Kadr, zoom, rəng | 10 |
| Hekayə: aydın mesaj, yaxşı sonluq | 10 |
| Texniki: qüsur, qara kadr, sinxron problemi yoxdur | 5 |

Hər düzəliş `[plan]` (Dizaynerə gedir) və ya `[execution]` (birbaşa Montajçıya gedir) kimi işarələnir. Konkret olur: "0:04–0:06 altyazı çənəni örtür; position_y 0.68 → 0.74", "altyazılar daha yaxşı ola bilər" yox.

**Nəticə:** `review/round_<N>.md` və hökm: `SHIP` (≥ 85, bloker yoxdur) və ya `REVISE`.

## 3.4 Niyə məhz dörd agent?

| Prinsip | Faydası |
|---|---|
| **Planlaşdıran icra etmir** | Dizayner render detalları ilə yüklənmir, Montajçı yaradıcı qərarları dəyişmir |
| **Yoxlayan düzəltmir** | Yoxlayıcı öz işini müdafiə etmir, obyektiv qalır |
| **Fayl ilə ünsiyyət** | Hər addımın nəticəsi diskdə qalır: işi istənilən yerdən davam etdirmək olar |
| **Ayrı kontekst** | Yüzlərlə kadr və log Direktorun kontekstini doldurmur |
| **Raund limiti** | Sonsuz dövr və token israfı olmur |

## 3.5 Öz agentinizi yaratmaq

Nümunə: paylaşım mətnlərini yazan `post-writer` agenti.

1. `agents/post-writer.md` faylını yaradın:

   ```markdown
   ---
   name: post-writer
   description: Use after the final render. Writes the social media caption, hashtags and YouTube description for output/<name>_final.mp4 into output/<name>_post.md.
   tools: Read, Write, Glob, Grep
   model: sonnet
   ---

   You are the **Post Writer**. Read research/analysis.md and the final transcript.
   Write output/<name>_post.md with:
   - Instagram/TikTok caption in the video's language (hook line first, max 150 words)
   - 5–10 hashtags
   - YouTube title (max 70 chars) and description
   Use only claims the speaker actually made. Never invent links or CTAs.
   ```

2. Quraşdırın:

   ```bash
   sh install.sh
   ```

3. `CLAUDE.md` faylına əlavə edin: "The team" bölməsinə `5. **post-writer**: ...` sətrini, "Pipeline"-ın 8-ci addımına isə "→ `post-writer`".
4. Claude Code-u yenidən başladın və `/agents` ilə yoxlayın.

### Yaxşı agent yazmağın qaydaları

- **`description` triggerdir.** "Use FIRST on any new raw video", "Use after every render" kimi yazın: nə vaxt və nədən sonra.
- **Minimal alət icazəsi verin.** Yoxlayıcıya `Edit` verməyin, tədqiqatçıya render aləti verməyin.
- **"Read first" bölməsi yazın.** Agent hansı faylları oxumalıdır?
- **Nəticə faylını dəqiq göstərin.** Yol, format, JSON sxemi.
- **Konkret nümunələr verin.** Pis və yaxşı düzəliş nümunəsi modeli çox kömək edir.
- **Ucuz işlər üçün ucuz model seçin.** Mətn yazmaq üçün `sonnet` və ya `haiku` kifayətdir.
