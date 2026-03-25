import os
import sys

files = [
    ('472927855_1839928573479798_1282835946993821160_n (1).jpg', 'img-472927855.jpg'),
    ('473160647_946184120437407_739949574340249996_n.jpg', 'img-473160647.jpg'),
    ('548898186_17897378931290606_7559246262298961719_n.jpg', 'img-548898186.jpg'),
    ('549402075_17897378292290606_3407138265740468207_n.jpg', 'img-549402075.jpg'),
    ('549529987_17897387880290606_4248436146285475060_n.jpg', 'img-549529987.jpg'),
    ('549689635_17897376444290606_3748674531858504535_n.jpg', 'img-549689635.jpg'),
    ('552623423_17898194415290606_5427468378705362413_n.jpg', 'img-552623423.jpg'),
    ('554236966_17898194406290606_6047065591192430888_n.jpg', 'img-554236966.jpg'),
    ('651871469_17939389260015313_209033175371330089_n.jpg', 'img-651871469.jpg'),
    ('657276989_18077634635388098_4360433791161454011_n.jpg', 'img-657276989.jpg'),
    ('“Mysha — glowing with love, crowned with dreams 👑” (1).jpg', 'mysha-1.jpg'),
    ('“Mysha — glowing with love, crowned with dreams 👑” (2).jpg', 'mysha-2.jpg'),
    ('“Mysha — glowing with love, crowned with dreams 👑”.jpg', 'mysha.jpg'),
    ('“We walked without hurry, letting love set the pace. Between quiet smiles and intertwined hands (1).jpg', 'love-walk-1.jpg'),
    ('“We walked without hurry, letting love set the pace. Between quiet smiles and intertwined hands (2).jpg', 'love-walk-2.jpg'),
    ('“We walked without hurry, letting love set the pace. Between quiet smiles and intertwined hands (3).jpg', 'love-walk-3.jpg'),
    ('“We walked without hurry, letting love set the pace. Between quiet smiles and intertwined hands.jpg', 'love-walk.jpg'),
    ('“Wrapped in love, sealed with duaas ✨” (1).jpg', 'wrapped-love-1.jpg'),
    ('“Wrapped in love, sealed with duaas ✨” (2).jpg', 'wrapped-love-2.jpg'),
    ('“Wrapped in love, sealed with duaas ✨” (3).jpg', 'wrapped-love-3.jpg'),
    ('“Wrapped in love, sealed with duaas ✨” (4).jpg', 'wrapped-love-4.jpg'),
    ('“Wrapped in love, sealed with duaas ✨”.jpg', 'wrapped-love.jpg')
]

for old, new_name in files:
    try:
        if os.path.exists(old):
            os.rename(old, new_name)
    except Exception as e:
        print(f"Error renaming {old}: {e}")

for file in os.listdir('.'):
    if file.endswith('.html'):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        for old, new_name in files:
            content = content.replace(old, new_name)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print('Renamed and updated HTML successfully!')
