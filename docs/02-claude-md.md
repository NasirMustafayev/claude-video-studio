# 2. CLAUDE.md: Direktorun təlimatı

`CLAUDE.md` layihənin kök qovluğundakı xüsusi fayldır. Claude Code hər sessiyanın əvvəlində onu avtomatik oxuyur və təlimat kimi qəbul edir. Bu studiyada `CLAUDE.md` əsas Claude-u **Direktora** çevirir: o, özü montaj etmir, işi dörd sub-agent arasında bölür, nəticəni yoxlayır və qərar verir.

Fayl ingilis dilindədir, çünki model ingilis dilində yazılmış təlimatlara daha dəqiq əməl edir. Amma siz Claude ilə Azərbaycan dilində danışa bilərsiniz. Faylın özü: [../CLAUDE.md](../CLAUDE.md).

## 2.1 Bölmə-bölmə izah

### Başlıq və rol

```
You are the **Director**. ... You run the whole pipeline yourself with four subagents.
You stop when the video matches the reference examples or the round limit is reached.
```

Claude-a kim olduğunu və işin nə vaxt bitdiyini deyir: video nümunələrə uyğun gələndə və ya raund limiti dolanda.

### "Work on your own"

Direktor iş zamanı sual vermir. Ağlabatan qərar verir, onu `plan/decisions.md` faylına yazır və davam edir. Yalnız həqiqətən mümkün olmayan halda dayanır, məsələn `input/` boşdursa. Bu, avtonom işin açarıdır: siz videonu atıb gedirsiniz, qayıdanda nəticə hazır olur.

### "What is already in this folder"

Mövcud alətlərin cədvəli: hansı alət harada yerləşir və nə üçündür. Bu cədvəl olmasa, Claude hər dəfə təkəri yenidən icad edər. Orijinal faylda `../` ilə başlayan yollar var. Bunlar müəllifin kompüterindəki əlavə layihələrdir: Remotion layihəsi, podcast pipeline-ı, brend faylları. Sizdə bunlar yoxdursa, problem deyil: **Step 0** bölməsi deyir ki, `../` əlçatan deyilsə, onu keçib `skills/` və `tools/` ilə işləmək lazımdır.

### "Run commands through the style-copy runner"

Bütün `ffmpeg`, `npx` və `python` əmrləri `run.py` vasitəsilə işləyir. Belə olanda style-copy-nin yüklədiyi alətlərin düzgün versiyaları istifadə olunur, sistemdəki köhnə və ya fərqli versiyalar yox.

### "Overrides to the style-copy skill"

`style-copy` skill-i adətən istifadəçiyə suallar verir: "Quraşdırma yüklənsin?", "Hansı nümunə əsasdır?". Studiya avtonom işlədiyi üçün bu bölmə həmin sualların cavabını əvvəlcədən verir:

- Quraşdırma əvvəlcədən təsdiqlənib. Yalnız böyük AI səs gücləndiricisi üçün icazə soruşulur.
- Bir neçə nümunə olanda əsas nümunəni və qarışığı Dizayner seçir.
- Üfüqi nümunə olsa belə, çıxış şaquli (9:16) olur.
- Transkripsiyadakı açıq-aşkar səhvləri Direktor özü düzəldir və qeyd edir.

### "Folders"

Hər qovluğun nə üçün olduğunu göstərir. Agentlər bir-birinə uzun mətn yox, **fayl yolları** ötürür. Məsələn, tədqiqatçı `research/analysis.md` yazır, Dizayner onu oradan oxuyur. Bu, kontekst pəncərəsinə və tokenlərə qənaət edir.

### "The team"

Dörd agentin qısa təsviri. Agentlərin tam təlimatları `.claude/agents/` qovluğundadır, bax: [03-sub-agentler.md](03-sub-agentler.md).

### "Step 0: install the team"

İlk işə salınmada agentlər və skill-lər `.claude/` qovluğuna köçürülməyibsə, Direktor bunu özü edir. Sub-agentlər sessiyada hələ görünmürsə (Claude Code onları sessiyanın əvvəlində yükləyir), Direktor hər agentin təlimatını özü, eyni ardıcıllıqla icra edir. `install.sh` də eyni işi görür.

### "Pipeline"

Səkkiz addım: toolbox → qəbul → tədqiqat → dizayn → render → yoxlama → dövr → təhvil. Ətraflı: [04-is-axini.md](04-is-axini.md).

### "Rules"

Pozulmaz qaydalar: `input/` qovluğuna toxunulmur, çıxış formatı, səs səviyyəsi, altyazılar, musiqi lisenziyası, nümunələrin materialından istifadə qadağası, heç nəyin yüklənməməsi.

### "Commands Nasir may say"

Qısa əmrlər və onların mənası. Məsələn, "shorter" yazılanda tədqiqat yenidən aparılmır, sadəcə plan qısaldılır.

## 2.2 Öz studiyanıza uyğunlaşdırmaq

1. **Adı dəyişin.** Faylda "Nasir" sözünü öz adınızla əvəz edin:

   ```bash
   sed -i '' 's/Nasir/Aysel/g' CLAUDE.md agents/*.md
   ```

   Linux-da `sed -i 's/Nasir/Aysel/g' ...` yazın.

2. **Alətlər cədvəlini yeniləyin.** Sizdə olmayan `../` sətirlərini silin, öz alətlərinizi əlavə edin.
3. **Daimi arzularınızı əlavə edin.** Hər videoda təkrarlanan istəkləri "Rules" bölməsinə yazın. Müəllifin öz studiyasında belə qaydalar var:
   - "No legs on screen" (ayaqlar kadrda görünməsin)
   - "Texture backgrounds, never photos" (fon yalnız tekstura olsun, foto yox)
   - "Cut stutters, pauses and repeats"
   - "Every job also gets a no-SFX copy" (Meta SFX lisenziyası yalnız IG/FB üçündür)
   - "Don't invent claims, CTAs or links he didn't say"
4. **Platformanı dəyişin.** Əsasən üfüqi YouTube videoları edirsinizsə, `1080×1920` əvəzinə `1920×1080` yazın.
5. **Keyfiyyət həddini tənzimləyin.** `Score ≥ 85` və `Max 4 rounds` dəyərləri tokenlə keyfiyyət arasındakı balansdır. Daha sürətli nəticə üçün 80 bal və 2 raund qoya bilərsiniz.
6. **Dəyişdikdən sonra** Claude Code-u yenidən başladın, ya da `/clear` yazın, ki yeni `CLAUDE.md` oxunsun.

## 2.3 Yaxşı CLAUDE.md yazmağın qaydaları

- **Qısa və konkret olsun.** "Keyfiyyətli et" yox, "−14 LUFS, true peak ≤ −1 dB" yazın.
- **Rolu və bitmə şərtini əvvəldə yazın.** Model nə vaxt dayanacağını bilməlidir.
- **Sualları əvvəlcədən cavablandırın.** Avtonom iş üçün "sual vermə, qərar ver və qeyd et" qaydası vacibdir.
- **Qadağaları ayrıca siyahıda saxlayın.** "Never" ilə başlayan sətirlər ən yaxşı işləyir.
- **Fayl yollarını tam yazın.** Model nəyin harada olduğunu təxmin etməməlidir.
- **Bir qərar jurnalı tələb edin** (`plan/decisions.md`). Sonradan "niyə belə etdi?" sualına cavab tapmaq asan olur.
