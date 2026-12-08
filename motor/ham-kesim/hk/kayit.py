# kayit.py: ham kesim bitince videonun ContentOS kaydını yazar: durum.json'da ham_kesim alanı, aşama ve sıradaki adım; gunluk.md'ye blok.
# Kayıtta yalnız kendi alanlarına dokunur; günlük yalnız eklenir.
import os, json
from .ortak import joku, jyaz, bugun, simdi, fmt

SURUM = 'ham-kesim motoru 1.0'


def girdiler(v): return [v.k('kesim_aralik.json'), v.i('kontrol.txt'), v.k('kesim_denetim.txt')]


def calis(v, butce):
    ar = joku(v.k('kesim_aralik.json')); kr = joku(v.k('kesim_karar.json'), {}); ay = joku(v.k('kesim_ayar.json'), {})
    kontrol = open(v.i('kontrol.txt')).read() if os.path.exists(v.i('kontrol.txt')) else ''
    temiz = 'sorun yok' in kontrol
    inc = open(v.k('kesim_inceleme.txt')).read().split('\n') if os.path.exists(v.k('kesim_inceleme.txt')) else []
    nat = sum(1 for x in inc if x.startswith('AT'))
    cikti = [os.path.basename(v.cikti(k['etiket'])) for k in v.kameralar] + [os.path.basename(v.cikti_ses())]
    p = os.path.join(v.klasor, 'durum.json'); d = joku(p)
    if d is None:
        d = dict(ad=v.id, baslik=v.cikti_ad, acildi=bugun(), asama=0, asama_adi='Kayıt aç', acik_malzeme=[], acik_notlar=[], motora_cekilecek=[])
    d['guncellendi'] = bugun(); d['hat_klasoru'] = f'videolar/{v.id}/kurgu'
    d.setdefault('kaynak', {})
    d['kaynak'].update(ham=v.ayar['kaynak_klasor'], kameralar={k['ad']: k['dosya'] for k in v.kameralar},
                       ses=(v.ayar.get('ses') or {}).get('dosya') or f"{v.kam(v.ses_kamera)['etiket']} kameranın sesi", kaynak_sure=fmt(ar['kaynak_sure']))
    if ar.get('eslem'): d['kaynak']['eslem'] = ar['eslem']
    d['ham_kesim'] = dict(motor=SURUM, aralik=len(ar['aralik']), kare=sum(n for _, n in ar['aralik']), kaynak_sn=ar['kaynak_sure'], kesilmis_sn=ar['kesilmis_sure'],
                          atilan_yer=nat, zamanla_atilan=len(kr.get('atzaman', [])), es=kr.get('es', []), kare_denetimi='temiz' if temiz else 'sorun var (kurgu/ham_is/kontrol.txt)',
                          cikti_klasor=v.ayar.get('cikti_klasor') or v.ayar['kaynak_klasor'], ciktilar=cikti,
                          dosyalar=['kesim_aralik.json', 'kesim_ayar.json', 'kesim_karar.json', 'kesim_inceleme.txt', 'kesim_denetim.txt', 'dokum_ham.jsonl', 'dokum_kesilmis.jsonl'])
    d['sure'] = fmt(ar['kesilmis_sure'])
    if (d.get('asama') or 0) <= 1:
        d['asama'] = 1; d['asama_adi'] = 'Ham kesim'
        d['sonraki_adim'] = ("Claude'da: kesim_denetim.txt'e bakış (kalmış tekrar, gizli söz, yanlış atılan); gerekirse kesim_ayar.json ve motorla yama. "
                             "Sonra Murathan'da: kesilmiş videolara bakış. Sonra Claude'da: kurgu haritası (kilit 1).")
    jyaz(p, d)
    satir = [f"\n## {bugun()}\n",
             f"- Ham kesim ({SURUM}, {simdi()}): kaynak {fmt(ar['kaynak_sure'])} → kesilmiş {fmt(ar['kesilmis_sure'])} ({len(ar['aralik'])} aralık). "
             f"Atılan {nat} yer (tekrar, takılma, ara); elle verilen karar: at {len(ay.get('at', []))}, tut {len(ay.get('tut', []))}, zamanla atılan {len(ay.get('atzaman', []))}, zamanla tutulan {len(ay.get('tutzaman', []))}.",
             f"- Kare denetimi: {'temiz' if temiz else 'SORUN VAR, kurgu/ham_is/kontrol.txt'}. Çıktılar: " + ', '.join(f'«{c}»' for c in cikti) + '.',
             "- Denetim dosyası: kurgu/kesim_denetim.txt (Claude'un bakışı bekliyor).\n"]
    with open(os.path.join(v.klasor, 'gunluk.md'), 'a') as f: f.write('\n'.join(satir))
    return 'tamam', f"kayıt yazıldı; kare denetimi {'temiz' if temiz else 'sorunlu'}"
