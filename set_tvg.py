import json
with open("channels_master.json", encoding="utf-8") as f:
    channels = json.load(f)

# slug -> tvg_id که EPG سپهر/پرشیانا داره (نام کانال‌ها مقابل این دو منبع تطبیق داده شد)
TVG_MAP = {
    "tv1": "IRIB1.ir",
    "tv2": "IRIB2.ir",
    "tv3": "IRIB3.ir",
    "tv4": "IRIB4.ir",
    "tehran": "TehranTV.ir",
    "ifilm": "iFilmPersian.ir",
    "irinn": "IRINN.ir",
    "irinn2": "IRINN2.ir",
    "nasim": "Nasim.ir",
    "varzesh": "VarzeshTV.ir",
    "hdtest": "Tamasha.ir",
    "pooya": "PooyaTV.ir",
    "namayesh": "NamayeshTV.ir",
    "mostanad": "IRIBMostanad.ir",
    "amouzesh": "AmouzeshTV.ir",
    "salamat": "SalamatTV.ir",
    "ofogh": "OfoghTV.ir",
    "omid": "IRIBOmid.ir",
    "faratar": "IRIBUHD.ir",
    "azarbayjangharbi": "WestAzerbaijanTV.ir",
    "sahand": "SahandTV.ir",
    "alborz": "AlborzTV.ir",
    "esfahan": "IsfahanTV.ir",
    "sabalan": "SabalanTV.ir",
    "ilam": "IlamTV.ir",
    "bushehr": "BoushehrTV.ir",
    "jahanbin": "JahanbinTV.ir",
    "abadan": "AbadanTV.ir",
    "khorasanrazavi": "KhorasanRazaviTV.ir",
    "atrak": "AtrakTV.ir",
    "khalijefars": "KhalijeFarsTV.ir",
    "khoozestan": "KhozestanTV.ir",
    "eshragh": "EshraghNetwork.ir",
    "semnan": "SemnanTV.ir",
    "hamoon": "HamoonTV.ir",
    "fars": "FarsTV.ir",
    "qazvin": "QazvinTV.ir",
    "kerman": "KermanTV.ir",
    "zagros": "ZagrosTV.ir",
    "dena": "DenaTV.ir",
    "kish": "KishTV.ir",
    "baran": "BaranTV.ir",
    "kordestan": "KordestanTV.ir",
    "taban": "YazdTV.ir",
    "aftab": "AftabTV.ir",
    "mahabad": "MahabadTV.ir",
    "sina": "HamedanTV.ir",
    "khavaran": "KhavaranTV.ir",
    "iribu": "RoyaTV.ir",
    "karoon": "KaroonTV.ir",
}

count = 0
for ch in channels:
    slug = ch.get("telewebion_slug","")
    if slug in TVG_MAP:
        ch["tvg_id"] = TVG_MAP[slug]
        print("  " + ch["name"] + " -> tvg-id=" + TVG_MAP[slug])
        count += 1

with open("channels_master.json", "w", encoding="utf-8") as f:
    json.dump(channels, f, ensure_ascii=False, indent=2)

print("\nSet tvg-id for " + str(count) + " channels")
