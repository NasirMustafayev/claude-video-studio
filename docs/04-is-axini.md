# 4. İş axını

## 4.1 Pipeline addım-addım

| # | Addım | Kim | Nəticə |
|---|---|---|---|
| 1 | **Toolbox**: alətləri yoxlamaq (ilk dəfə və ya nəsə xarab olanda) | Direktor | `plan/toolbox.md` |
| 2 | **Qəbul**: `input/`-dakı ən yeni video, `references/notes.md` | Direktor | `style-copy/<ad>/analysis/notes.md` |
| 3 | **Tədqiqat** | video-researcher | `research/analysis.md`, `research/references.md` |
| 4 | **Dizayn** | video-designer | `plan/edit_plan.md/.json` |
| 5 | **Render** | video-worker | `output/<ad>_v1.mp4` |
| 6 | **Yoxlama** | video-reviewer | `review/round_1.md` |
| 7 | **Dövr**: bal < 85 olarsa düzəliş, ən çox 4 raund | Dizayner / Montajçı / Yoxlayıcı | `v2`, `v3`, … |
| 8 | **Təhvil** | Direktor | `<ad>_final.mp4`, `<ad>_thumb.jpg`, `<ad>_post.md` |

Hər raund `plan/decisions.md` faylına bir sətir yazır, məsələn:

```
2026-12-19 v3: frame bottom = matte cut line (fixes sleeve notch); new per-shot transitions; score n/a (owner review)
```

## 4.2 Hazırlıq

```
input/
  mənim_videom.mov
references/
  links.txt        ← https://www.instagram.com/reel/... (hər sətirdə bir link)
  notes.md         ← arzularınız (istəyə bağlı)
  ref_video.mp4    ← və ya birbaşa fayl
```

`references/notes.md` nümunəsi: [examples/notes.md](../examples/notes.md). Burada yazdığınız hər şey sözbəsöz `style-copy/<ad>/analysis/notes.md` faylına köçürülür və bütün agentlər ona əməl edir.

> Nümunələrin yüklənməsi platformanın qaydalarına tabedir. Yükləmə alınmasa, videonu özünüz yükləyib `references/` qovluğuna qoyun.

## 4.3 Əmrlər

Claude Code-a sadə dildə yaza bilərsiniz. `CLAUDE.md` bu əmrləri tanıyır:

| Əmr | Nə olur |
|---|---|
| `edit the new video` | Ən yeni video üçün tam pipeline |
| `make it like reference 2` | Əsas nümunə dəyişir, Dizayner planı yenidən yazır |
| `take the captions from the TikTok one` | Element mix dəyişir |
| `shorter` / `30 seconds` | Tədqiqat saxlanılır, plan yeni uzunluğa görə yazılır |
| `just review` | Yalnız yoxlayıcı son versiyaya baxır |

Azərbaycan dilində də olar: "yeni videonu montaj et", "2-ci nümunə kimi et", "30 saniyəlik et", "sadəcə yoxla".

### Düzəliş istəmək

Videoya baxandan sonra qeydlərinizi bir mesajda yazın. Ekran görüntüsü əlavə etmək çox kömək edir:

```
1) sağ çiynim kəsilib, kadra sığdır
2) başımın ətrafında ağ ləkələr görünür
3) sonda görüntü donur, səs davam edir
4) pauzaları və təkrarladığım cümlələri kəs
QA lazım deyil, özüm yoxlayacam.
```

"QA lazım deyil" yazsanız, Direktor yoxlayıcı raundunu keçir və vaxta qənaət edir.

## 4.4 Nəticələr

```
output/
  <ad>_v1.mp4, _v2.mp4 …     ← qaralamalar (veryfast)
  <ad>_final.mp4             ← final (slow preset)
  <ad>_final_nosfx.mp4       ← səs effektsiz nüsxə (lazım olarsa)
  <ad>_thumb.jpg             ← örtük
  <ad>_post.md               ← caption, 5–10 hashtag, format
```

`*_post.md` nümunəsi:

```markdown
## Instagram / TikTok
Salam! Mən Nəsir — 5 ildən artıqdır IT, 2 ildir AI sahəsindəyəm. ...
#süniintellekt #texnologiya #ai #azərbaycan ...

## YouTube Shorts
Başlıq: ...
Təsvir: ...
```

## 4.5 Vaxt və resurs

| Mərhələ | Təxmini vaxt (1 dəq. video, M-seriya Mac) |
|---|---|
| Tədqiqat (transkripsiya + 2 nümunə) | 5–10 dəq. |
| Cutout (RVM, CPU, 1440p proxy) | 10–20 dəq. |
| Remotion render (qaralama) | 5–15 dəq. |
| Yoxlama | 3–5 dəq. |

4K orijinalla işləmək bu vaxtları 3–5 dəfə artırır. Ona görə əvvəlcə proxy hazırlayın, bax: [05-tecrube.md](05-tecrube.md).

## 4.6 Uzun sessiyalar

- Hər video üçün yeni sessiya açın, ya da `/clear` yazın: kontekst təmiz olur.
- Kontekst dolanda Claude Code onu avtomatik xülasə edir (`/compact`). Bütün vacib məlumat onsuz da fayllardadır (`plan/`, `research/`, `review/`), ona görə iş itmir.
- Uzun render-ləri Direktor arxa fonda işlədir. "progress?" yazaraq vəziyyəti soruşa bilərsiniz.
