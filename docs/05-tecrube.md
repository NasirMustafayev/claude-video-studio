# 5. Təcrübədən dərslər

Bu dərslər real layihələrdən gəlir: talking-head Reels, tanıtım videosu, podcast kəsikləri. Hər biri bir problemin və onun həllinin qısa təsviridir. Bunları `CLAUDE.md` faylına qayda kimi də əlavə edə bilərsiniz.

## 5.1 4K → əvvəlcə proxy

**Problem:** iPhone-un 4K HDR (HLG/Dolby Vision) videosu hər addımda yavaş dekod olunur: transkripsiya, kadr çıxarma, cutout, render. Bu çox CPU və token sərf edir.

**Həll:** orijinaldan bir dəfə 1440×2560 SDR proxy hazırlayın və bütün işi onunla görün. Yalnız final render üçün lazım olsa, orijinala qayıdın.

```bash
ffmpeg -i input/video.MOV -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1440:2560" -c:v libx264 -crf 16 -preset fast -c:a copy work/proxy.mp4
```

`style-copy`-nin `hdr.py` skripti bunu avtomatik edir.

## 5.2 Pəltəkləmələri və təkrarları tapmaq

**Problem:** bütün videonun birdəfəlik transkripsiyası təkrarları "gizlədir": Whisper təkrarlanan sözü çox vaxt bir dəfə yazır.

**Həll:**

1. Səsi səssiz yerlərdən hissələrə bölün və **hər hissəni ayrıca** transkripsiya edin. Belə olanda təkrarlar görünür.
2. Söz-söz vaxtları alın: `whisper-cli ... -ml 1 -sow -ojf`.
3. Cut list-də hər silinən hissəni səbəbi ilə yazın:

   ```
   30.55–31.22  ilk "sizin" (pəltəkləmə)
   33.43–34.90  yanlış başlanğıc + pauza
   ```

4. 0,20 saniyədən uzun pauzaları 0,15 saniyəyə qısaldın: söz sonuna 0,07 s, növbəti sözdən əvvəl 0,08 s saxlayın. Nitq təbii qalır.
5. Danışanın sözlərini **yenidən yazmayın**: yalnız kəsin.

## 5.3 Donmuş görüntü (səs gedir, şəkil donur)

**Problem:** Remotion uzun (60 saniyədən çox) şəffaf WebM fayllarında axtarışı (seek) bəzən edə bilmir, video sonda donur.

**Həll:** cutout-u **hər kəsik üçün ayrıca qısa fayla** bölün (`public/full/p01.webm`, `p02.webm` …) və hər kadrı öz faylının içində göstərin. Render-dən sonra hər saniyə üçün kadrlar arasındakı fərqi ölçün: fərq sıfırdırsa, görüntü donub.

## 5.4 Cutout: başın ətrafındakı ağ ləkələr

**Problem:** Robust Video Matting (RVM) ağ divar fonunda saçın kənarında ağ "ləkələr" qoyur, xüsusilə baş tərpənəndə.

**Həll** (kamera hərəkətsizdirsə):

1. Boş divarın **clean plate**-ini hazırlayın: bütün kadrların median-ı.
2. Yalnız baş zonasında alpha-nı fon fərqi ilə məhdudlaşdırın: `alpha = min(alpha, key)`, burada `key = clip((max|C − B| − 14) / 26)`.
3. Kənarı 10% daraldın (erode) və rəngi fondan ayırın: `F = (C − (1 − a)·B) / max(a, 0.35)`.
4. Zonanı **çənə xəttinə qədər** və başın eninə görə məhdudlaşdırın. Əks halda çiyinlər də kəsilir.

## 5.5 Bədən kadrın kənarında düz kəsilməlidir

**Problem:** stulu silmək üçün aşağı küncləri maska ilə kəsdik, amma maska qolu da kəsdi və kadrda "çentik" göründü.

**Həll:** kadrın **aşağı kənarını maskanın kəsik xəttinə** bərabər edin. Bədən kadrın kənarı ilə təmiz kəsilir, stul da görünmür. Ümumi qayda: insanı kadrın ortasında, çiyinləri tam görünən şəkildə yerləşdirin.

## 5.6 Motion graphics: kadrı canlı saxlamaq

Talking-head videoda tamaşaçını saxlayan əlavələr:

- Hər kəsikdə fərqli keçid: zoom, flash, push, glitch. Bölmə dəyişəndə rəngli zolaq (shutter) ilə wipe.
- Kiçik jump-cut-larda növbə ilə 1,07 dəfə punch-in. Kəsik təsadüfi yox, qəsdən edilmiş görünür.
- Açar sözdə başın arxasından çıxan halqalar, böyük sözlərin altında çəkilən xətt.
- Rəqəmlər sayılaraq artır: "5+ il".
- Sözün mənasına uyğun effekt: "suallar" sözündə sual işarələri, "bəyənmək" sözündə ürəklər.
- Yuxarıda bölmə işarələri olan progress bar.
- Yazılar başın **üstündə** olsun, üzü örtməsin.

## 5.7 Səs effektləri və lisenziya

- Musiqi yalnız royalty-free olmalıdır.
- Meta Sound Collection effektləri yalnız **Instagram və Facebook** üçün lisenziyalıdır. Ona görə hər iş üçün iki nüsxə hazırlayın: `_v3.mp4` (SFX ilə, IG/FB üçün) və `_v3_nosfx.mp4` (YouTube və TikTok üçün).
- Nümunə videonun musiqisini heç vaxt götürməyin.

## 5.8 Token və vaxta qənaət

- Agentlərə **qısa brief** verin və fayl yollarını ötürün, uzun mətn yox.
- Uzun gözləmə dövrlərindən (polling) qaçın: render-i arxa fonda işə salın, bitəndə yoxlayın.
- Hər addımın skriptini (`work/build_v<N>.sh`) saxlayın: təkrar render bir əmrdir.
- Paralel işləyin. Cutout-u 4 hissəyə bölüb paralel işlətmək vaxtı təxminən 3 dəfə azaldır. macOS-da `xargs -I` uzun əmrlərdə xəta verir, onun əvəzinə `&` + `wait` istifadə edin.

## 5.9 Dil və mətn

- Azərbaycan dilində düzgün yazılış vacibdir: ə, ı, ö, ü, ğ, ş, ç. Şriftin bu hərfləri dəstəklədiyini yoxlayın (Inter, Montserrat dəstəkləyir).
- Danışanın demədiyi iddiaları, CTA-ları və linkləri əlavə etməyin.
- Altyazıdakı şübhəli sözləri danışana göstərin: o, öz səsini qulaqla yoxlasın.

## 5.10 Sahibi özü yoxlayanda

Siz "QA lazım deyil, özüm baxacam" desəniz, Direktor yoxlama raundunu keçir. Belə olanda sizin qeydləriniz yoxlama hesabatı rolunu oynayır. Bütün qeydləri bir mesajda, nömrələnmiş şəkildə və mümkünsə ekran görüntüsü ilə yazın.
