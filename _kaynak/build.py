# Tüm sayfaları üretir:  python3 _kaynak/build.py
import os,re,html,json
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE='https://idagida.com.tr/';VID='https://idagida.com.tr/wp-content/uploads/'
L=('tr','en','fr')
# --- içerik -----------------------------------------------------------------
# anahtar: grup, sluglar, menü adları, girişler, kapak, foto[(dosya,(tr,en,fr))], video[(yol,poster,dik,başlıklar)], sürü durumu, eski adresler
P={}
def p(k,grup,slug,ad,giris,kapak=None,foto=(),video=(),suru=None,eski=(),**x):P[k]=dict(k=k,grup=grup,slug=slug,ad=ad,giris=giris,kapak=kapak,foto=foto,video=video,suru=suru,eski=eski,**x)
p('sirket','hak',('sirketimiz','company','notre-compagnie'),('Şirketimiz','Our company','Notre compagnie'),
 ("1997'den beri Lapseki'de çipura, levrek, granyöz ve kalkan üretiyoruz.","Producing sea bream, sea bass, meagre and turbot in Lapseki since 1997.","Production de dorade royale, de bar, de maigre et de turbot à Lapseki depuis 1997."),'tesis',eski=('sirket','en/company','fr/notre-compagnie'),
 metin=(("İDA GIDA A.Ş., 1997 yılında Çanakkale’nin Lapseki ilçesi Kemiklialan köyü yakınlarında kurulan kuluçkahanesinde çipura, levrek, granyöz ve kalkan üretmektedir. 30.000 m² üstüne kurulan ve sürekli yenilenen ve günümüzün çevresel koşullarına uyarlanan 7.000 m²’lik kapalı tesisinde lisanslı olarak senede 39.000.000 yavru üretim kapasitesine sahiptir.","İDA GIDA A.Ş., ayrıca, toprak havuzlarında çipura, levrek, granyöz ve kalkan yetiştirmektedir."),
 ("IDA GIDA SA, founded in 1997 and based in Lapseki-Kemiklialan, is specialized in hatchery production of gilthead sea bream (Sparus aurata), sea bass (Dicentrarchus labrax), meagre (Argyrosomus regius) and turbot (Scophthalmus maximus) in the Çanakkale region (Dardanelles). Settled on over 30,000 m², its 7,000 m² of production facilities, constantly renovated and adapted to environmental requirements, have an authorized capacity of 39,000,000 juveniles per year.","IDA GIDA SA also produces sea bream, sea bass, meagre and turbot in earthen ponds."),
 ("IDA GIDA SA, créée en 1997 et implantée à Lapseki-Kemiklialan, est spécialisée dans la production alevinière et juvénile de dorade royale (Sparus aurata), de bar (Dicentrarchus labrax), de maigre (Argyrosomus regius) et de turbot (Scophthalmus maximus) dans le département de Çanakkale (Dardanelles). Le site s’étend sur plus de 30.000 m² dont 7.000 en unités de production, constamment rénovées et adaptées aux impératifs environnementaux de nos jours, avec une capacité autorisée de production de 39.000.000 juvéniles par an.","IDA GIDA SA possède également des bassins en terre pour l’élevage de dorade royale, de bar, de maigre et de turbot.")),rakam=True,foto=[('v-tesis-2',("Deniz kıyısındaki kuluçkahane","The hatchery by the sea","L’écloserie au bord de la mer")),('sevkiyat-havuz',("Tesisin içinden: sevkiyat havuzları","Inside the facility: transport tanks","À l’intérieur : bassins d’expédition"))])
p('misyon','hak',('misyonumuz','mission','notre-mission'),('Misyonumuz','Our mission','Notre mission'),('','',''),'sevkiyat-havuz',eski=('misyon','en/mission','fr/notre-mission'),
 metin=(("İDA GIDA A.Ş., tam çevre duyarlılığı ve çalışanlarına hakkaniyet ilkelerini gözeterek; akuakültür ürünlerini geliştirmek suretiyle tüm üretim zincirine hakim olmayı hedefleyip bu sayede de dünya pazarına açılmak istemektedir.",),
 ("IDA GIDA SA, in total respect of the environmental imperatives and the rights of its employees, aims to have control over the entire aquaculture production cycle while diversifying its products, and thus open up to the international market.",),
 ("IDA GIDA SA, dans le total respect des impératifs environnementaux et des droits de ses collaborateurs, a pour ambition d’avoir la mainmise sur l’ensemble du cycle de production aquacole tout en diversifiant ses produits et ainsi de s’ouvrir au marché international.",)))
p('vizyon','hak',('vizyonumuz','vision','notre-vision'),('Vizyonumuz','Our vision','Notre vision'),('','',''),'havuz',eski=('vizyon','en/vision','fr/notre-vision'),
 metin=(("İDA GIDA A.Ş., Türkiye’nin tarımsal üretim alanında önemli bir atılım yaparak ekonomisini bu yönde geliştireceği öngörüsü ile, akuakültür ve topraklı tarım alanlarında projeler geliştirmekte olup; katma değeri yüksek, ihracat potansiyeli bulunan bu ürünler ile ilgili gerekli geliştirici adımları atmaktadır.",),
 ("IDA GIDA SA, in anticipation of a major development of Turkey through its agricultural economy, continues its research projects in the fields of aquaculture and agriculture in order to contribute to this growth by targeting high value-added products for export.",),
 ("IDA GIDA SA, en prévision du grand essor de la Turquie grâce à son économie agricole, poursuit ses projets dans les domaines aquacole et agricole afin de contribuer à ce développement en visant les produits à forte valeur ajoutée destinés à l’exportation.",)))
p('belge','hak',('sertifikalar','certificates','certificats'),('Sertifikalar','Certificates','Certificats'),("Üretim belgelerimiz ve GLOBALG.A.P. sertifikalarımız. Büyütmek için belgeye tıklayın.","Our production licences and GLOBALG.A.P. certificates. Click a document to enlarge it.","Nos licences de production et certificats GLOBALG.A.P. Cliquez sur un document pour l’agrandir."),'laboratuvar',eski=('sertifikalar','en/certificates','fr/certificats'),
 belge=[('belge-yetistiricilik',("Su Ürünleri Yetiştiricilik Belgesi","Aquaculture licence","Licence d’aquaculture"),("Tarım ve Orman Bakanlığı, belge no 17-12","Ministry of Agriculture and Forestry, no. 17-12","Ministère de l’Agriculture et des Forêts, n° 17-12")),
 ('belge-kulucka',("Su Ürünleri Kuluçkahane Belgesi","Hatchery licence","Licence d’écloserie"),("Tarım ve Köyişleri Bakanlığı, 2007, belge no B.17.05.0018","Ministry of Agriculture and Rural Affairs, 2007, no. B.17.05.0018","Ministère de l’Agriculture et des Affaires rurales, 2007, n° B.17.05.0018")),
 ('belge-gap22-1',("GLOBALG.A.P. 2022","GLOBALG.A.P. 2022","GLOBALG.A.P. 2022"),("Levrek ve çipura. Geçerlilik: 4 Nisan 2022 – 3 Nisan 2023","Sea bass and sea bream. Valid 4 April 2022 – 3 April 2023","Bar et dorade royale. Valable du 4 avril 2022 au 3 avril 2023")),
 ('belge-gap22-2',("GLOBALG.A.P. 2022 eki","GLOBALG.A.P. 2022 annex","Annexe GLOBALG.A.P. 2022"),("Üretim yeri: Kemiklialan","Production site: Kemiklialan","Site de production : Kemiklialan")),
 ('belge-gap19-1',("GLOBALG.A.P. 2019","GLOBALG.A.P. 2019","GLOBALG.A.P. 2019"),("Levrek ve çipura. Geçerlilik: 22 Mayıs 2019 – 3 Nisan 2020","Sea bass and sea bream. Valid 22 May 2019 – 3 April 2020","Bar et dorade royale. Valable du 22 mai 2019 au 3 avril 2020")),
 ('belge-gap19-2',("GLOBALG.A.P. 2019 eki","GLOBALG.A.P. 2019 annex","Annexe GLOBALG.A.P. 2019"),("Üretim yeri: Kemiklialan","Production site: Kemiklialan","Site de production : Kemiklialan"))])
p('haber','hak',('haberler','news','actualites'),('Haberler','News','Actualités'),('','',''),'marina-2',eski=('haberler','en/news','fr/infos'),
 haber=[(("Çanakkale Marinası akvaryumu","Çanakkale Marina aquarium","Aquarium de la marina de Çanakkale"),("Çanakkale Marinası'ndaki deniz akvaryumu İda Gıda'nın katkılarıyla kuruldu.","The marine aquarium at Çanakkale Marina was set up with the support of İda Gıda.","L’aquarium marin de la marina de Çanakkale a été installé avec le soutien d’İda Gıda."),('marina-1','marina-3','marina-2')),
 (("Deniz Bilimleri Fakültesi'nden teşekkür belgesi","Certificate of appreciation from the Faculty of Marine Sciences","Remerciements de la Faculté des sciences marines"),("Çanakkale Onsekiz Mart Üniversitesi Deniz Bilimleri ve Teknolojisi Fakültesi, fakülteye yaptığımız katkılar için şirketimize teşekkür belgesi verdi.","Çanakkale Onsekiz Mart University’s Faculty of Marine Sciences and Technology thanked our company for its contributions to the faculty.","La Faculté des sciences et technologies marines de l’Université Çanakkale Onsekiz Mart a remercié notre société pour ses contributions."),('haber-3','haber-2','haber-1')),
 (("Avrupa Birliği Leonardo da Vinci programı","EU Leonardo da Vinci programme","Programme européen Leonardo da Vinci"),("Çanakkale Onsekiz Mart Üniversitesi Su Ürünleri Fakültesi'nin genç mezunlara İskoçya'da balık üretimi eğitimi veren 2006 projesine katkımız için aldığımız teşekkür belgesi.","Certificate of appreciation for our contribution to the 2006 project of the university’s Faculty of Fisheries, which trained young graduates in fish production in Scotland.","Remerciements pour notre contribution au projet 2006 de la Faculté des pêches, qui formait de jeunes diplômés à la production de poissons en Écosse."),('haber-4',))])
SP=[('cipura',('Çipura','Sea bream','Dorade royale'),'Sparus aurata',1),('levrek',('Levrek','Sea bass','Bar'),'Dicentrarchus labrax',2),('granyoz',('Granyöz','Meagre','Maigre'),'Argyrosomus regius',3),('kalkan',('Kalkan','Turbot','Turbot'),'Scophthalmus maximus',4)]
low=lambda s:s.replace('İ','i').replace('I','ı').lower() if s[0]!='I' else s.lower()
sl=dict(cipura=('cipura','sea-bream','dorade-royale'),levrek=('levrek','sea-bass','bar'),granyoz=('granyoz','meagre','maigre'),kalkan=('kalkan','turbot','turbot'))
ANF=dict(cipura=[('cipura-anac-2',("Çipura anaç havuzu","Sea bream broodstock tank","Bassin de géniteurs de dorade royale")),('cipura-anac-1',("Çipura anaçları","Sea bream broodstock","Géniteurs de dorade royale"))],levrek=[('levrek-anac',("Levrek anaç tankı","Sea bass broodstock tank","Bassin de géniteurs de bar"))],granyoz=[('granyoz',("Granyöz","Meagre","Maigre"))],kalkan=[('kalkan',("Kalkan","Turbot","Turbot"))])
ANE=dict(cipura=('cipura-anac','en/sea-bream-broodstock','fr/dorade-royale-geniteurs'),levrek=('levrek-anac','en/sea-bass-broodstock','fr/bar-geniteurs'),granyoz=('granyoz-anac','en/maigre-broodstock','fr/maigre-geniteurs'),kalkan=('kalkan-anac','en/turbot-broodstock','fr/turbot-geniteurs'))
AV=dict(cipura=[('2019/07/cipuranac-converted.mp4','v-cipura-anac',0,("Çipura anaçları","Sea bream broodstock","Géniteurs de dorade royale"))],levrek=[('2019/07/levrekanac.mp4','v-levrek-anac',0,("Levrek anaçları","Sea bass broodstock","Géniteurs de bar"))])
p('aku','ozet',('akuakultur','aquaculture','aquaculture'),('Akuakültür','Aquaculture','Aquaculture'),("Anaçtan sevkiyata kadar üretimin her aşaması kendi tesislerimizde.","Every stage of production, from broodstock to delivery, in our own facilities.","Chaque étape de la production, des géniteurs à la livraison, dans nos propres installations."),'larva')
for k,ad,la,n in SP:
 p('anac-'+k,'aku',tuple(a+b for a,b in zip(sl[k],('-anac','-broodstock','-geniteurs'))),(ad[0]+' anaç',ad[1]+' broodstock','Géniteurs de '+ad[2].lower()),
 (f"{ad[0]} anaçlarına kuluçkahanemizde bakıyoruz.",f"We keep our {ad[1].lower()} broodstock at our hatchery.",f"Nous élevons nos géniteurs de {ad[2].lower()} dans notre écloserie."),suru=n,foto=ANF[k],video=AV.get(k,()),eski=ANE[k],alt='kul',kucuk=dict(cipura='cipura-anac-2').get(k,ANF[k][0][0]),latin=la)
p('larva','aku',('larva','larvae','larves'),('Larva','Larvae','Larves'),("Çipura ve levrek larvaları kuluçkahanemizde ayrı bölümlerde büyür.","Sea bream and sea bass larvae grow in separate sections of our hatchery.","Les larves de dorade royale et de bar grandissent dans des sections séparées de notre écloserie."),'larva',[('larva',("Çipura larva bölümü","Sea bream larvae section","Section larves de dorade royale")),('levrek-larva',("Levrek larva bölümü","Sea bass larvae section","Section larves de bar"))],eski=('larva','en/larvae','fr/larves'),alt='kul')
p('alg','aku',('alg','algae','algues'),('Alg','Algae','Algues'),("Canlı yem zincirinin ilk halkası olan mikroalgleri kendi ünitemizde üretiyoruz.","We grow microalgae, the first link of the live feed chain, in our own unit.","Nous cultivons les microalgues, premier maillon de la chaîne des proies vivantes, dans notre propre unité."),'alg-1',[('alg-1',("Alg yetiştirme ünitesi","Algae growing unit","Unité de culture d’algues")),('alg-2',("Alg kültürleri","Algae cultures","Cultures d’algues"))],eski=('alg','en/algae','fr/algues'),alt='yem')
p('rotifer','aku',('rotifer','rotifers','rotiferes'),('Rotifer','Rotifers','Rotifères'),("Rotiferler, larvaların beslenmesinde kullanılan mikroskobik canlı yemlerdir.","Rotifers are microscopic live feed used to nourish the larvae.","Les rotifères sont des proies vivantes microscopiques servant à nourrir les larves."),'rotifer',[('rotifer',("Rotifer ünitesi","Rotifer unit","Unité de rotifères"))],eski=('rotifer','en/rotifera','fr/rotiferes'),alt='yem')
p('artemia','aku',('artemia','artemia','artemia'),('Artemia','Artemia','Artemia'),("Artemia, larva beslemesinde rotiferden sonra kullanılan canlı yemdir.","Artemia is the live feed given to the larvae after rotifers.","L’artémia est la proie vivante donnée aux larves après les rotifères."),'artemia',[('artemia',("Artemia ünitesi","Artemia unit","Unité d’artémia"))],eski=('artemiatr','en/artemia-2','fr/artemia'),alt='yem')
p('buyutme','aku',('on-buyutme','pre-growing','pre-grossissement'),('Ön büyütme','Pre-growing','Prégrossissement'),("Yavrular sevkiyat boyuna gelene kadar ön büyütme havuzlarında kalır.","Juveniles stay in the pre-growing tanks until they reach delivery size.","Les juvéniles restent dans les bassins de prégrossissement jusqu’à la taille de livraison."),'buyutme',[('buyutme',("Ön büyütme havuzları","Pre-growing tanks","Bassins de prégrossissement"))],eski=('on-buyutme','en/spawning','fr/sevrage-alimentaire'),alt='bak')
p('shavuz','aku',('sevkiyat-havuzlari','transport-tanks','bassins-expedition'),('Sevkiyat havuzları','Transport tanks','Bassins d’expédition'),("Yola çıkacak yavrular önce bu havuzlarda toplanır.","Juveniles are gathered in these tanks before delivery.","Les juvéniles sont rassemblés dans ces bassins avant la livraison."),'sevkiyat-havuz',[('sevkiyat-havuz',("Sevkiyat havuzları","Transport tanks","Bassins d’expédition"))],eski=('sevkiyat-havuzlari','en/transport-ponds','fr/bassins-dexpedition'),alt='sev')
p('tir','aku',('sevkiyat-kamyonlari','transport-trucks','camions-expedition'),('Sevkiyat kamyonları','Transport trucks','Camions d’expédition'),("Canlı balıklar tanklı tırlarla karayolundan taşınır.","Live fish travel by road in trucks fitted with tanks.","Les poissons vivants voyagent par la route dans des camions équipés de cuves."),'tir',[('tir',("Balık tanklı tırımız","Our truck with fish tanks","Notre camion à cuves")),('tir-2',("Tesisin girişinde","At the facility entrance","À l’entrée du site"))],eski=('sevkiyat-kamyonlari','en/transport-trucks-2','fr/camions-dexpedition'),alt='sev')
p('gemi','aku',('sevkiyat-gemisi','transport-ship','bateau-expedition'),('Sevkiyat gemisi','Transport ship','Bateau d’expédition'),("Canlı balıklar deniz yoluyla Fish Fry 7 gemisiyle taşınır.","Live fish travel by sea aboard the Fish Fry 7.","Les poissons vivants voyagent par mer à bord du Fish Fry 7."),'gemi',[('gemi',("Fish Fry 7","Fish Fry 7","Fish Fry 7"))],[('2019/07/ship-converted.mp4','v-gemi',0,("Fish Fry 7 denizde","Fish Fry 7 at sea","Fish Fry 7 en mer"))],eski=('sevkiyat-gemisi','en/transport-ship','fr/bateau-dexpedition'),alt='sev')
p('lab','aku',('laboratuvar','laboratory','laboratoire'),('Laboratuvar','Laboratory','Laboratoire'),("Yumurta ve larva gelişimini mikroskop altında izliyoruz.","We follow the development of eggs and larvae under the microscope.","Nous suivons le développement des œufs et des larves au microscope."),'yumurta',[('yumurta',("Mikroskopta bölünmeye başlamış balık yumurtaları","Fish eggs starting to divide, under the microscope","Œufs de poisson en début de division, au microscope")),('laboratuvar',("Laboratuvarımız","Our laboratory","Notre laboratoire"))],eski=('laboratuvar-2','en/laboratory','fr/laboratoire'),alt='bak')
p('arge','aku',('ar-ge','rd','rd'),('AR-GE','R&D','R&D'),("Araştırma ve geliştirme çalışmaları için ayrılmış tank ünitelerimiz.","Our tank units dedicated to research and development.","Nos unités de bassins dédiées à la recherche et au développement."),'arge-2',[('arge-2',("AR-GE ünitesi","R&D unit","Unité R&D")),('arge-1',("AR-GE tankları","R&D tanks","Bassins R&D"))],eski=('ar-ge','en/rd','fr/rd-2'),alt='bak')
p('toprak','aku',('toprak-havuzlar','earthen-ponds','bassins-en-terre'),('Toprak havuzlar','Earthen ponds','Bassins en terre'),("Çipura, levrek, granyöz ve kalkanı toprak havuzlarımızda da yetiştiriyoruz.","We also raise sea bream, sea bass, meagre and turbot in our earthen ponds.","Nous élevons aussi la dorade royale, le bar, le maigre et le turbot dans nos bassins en terre."),'havuz',[('havuz',("Havalandırıcılar çalışırken","Aerators at work","Aérateurs en marche")),('toprak-2',("Toprak havuz","Earthen pond","Bassin en terre")),('toprak-3',("Örtülü havuz kenarı","Lined pond edge","Bord de bassin bâché"))],eski=('toprak-havuzlar','en/ponds','fr/bassin-en-terre'),alt='bak')
p('urun','ozet',('urunlerimiz','products','nos-produits'),('Ürünlerimiz','Our products','Nos produits'),("Dört tür, yavru ve büyük boy.","Four species, as juveniles and full-size fish.","Quatre espèces, en juvéniles et en poissons adultes."),'levrek-yavru')
YF=dict(cipura=[],levrek=[('levrek-yavru',("Levrek yavruları","Sea bass juveniles","Juvéniles de bar"))],granyoz=[('granyoz-cizim',("Granyöz çizimi","Drawing of a meagre","Dessin d’un maigre"))],kalkan=[('kalkan-yavru',("Kalkan yavruları","Turbot juveniles","Juvéniles de turbot"))])
YV=dict(cipura=[('2019/07/cipurayavru-converted.mp4','v-cipura-yavru',0,("Çipura yavruları","Sea bream juveniles","Juvéniles de dorade royale"))],levrek=[('2019/07/levrekyavru-converted.mp4','v-levrek-yavru',0,("Levrek yavruları","Sea bass juveniles","Juvéniles de bar"))],kalkan=[('2023/03/6-Kalkan-yavru-video.mp4','v-kalkan-yavru',1,("Kalkan yavruları","Turbot juveniles","Juvéniles de turbot"))])
YE=dict(cipura=('cipura-yavrusu','en/sea-bream-juvenile','fr/dorade-royale-juvenile'),levrek=('levrek-yavrusu','en/sea-bass-juvenile','fr/bar-juvenile'),granyoz=('granyoz-yavrusu','en/maigre-juvenil','fr/maigre-juvenile'),kalkan=('kalkan-yavrusu','en/turbot-juvenil','fr/turbot-juvenile'))
BE=dict(cipura=('cipura-baligi-alyanak','en/sea-bream-sparus-aurata','fr/dorade-royale-sparus-aurata'),levrek=('levrek-baligi','en/sea-bass-dicentrarchus-labrax','fr/bar-dicentrarchus-labrax'),granyoz=('granyoz-baligi-kaya-levregi','en/meagre-argyrosomus-regius','fr/maigre-argyrosomus-regius'),kalkan=('kalkan',None,None))
BG=dict(cipura=("Gözlerinin arasındaki altın sarısı bantla tanınır. Büyük boyu alyanak olarak bilinir.","Recognised by the golden band between its eyes.","Reconnaissable à la bande dorée entre ses yeux."),levrek=("İnce uzun gövdeli, gümüş renkli bir Akdeniz balığı.","A slender, silver fish of the Mediterranean.","Un poisson élancé et argenté de la Méditerranée."),granyoz=("Kaya levreği adıyla da anılır, çok iri boylara ulaşabilir.","A close-textured fish that can grow very large.","Un poisson qui peut atteindre une très grande taille."),kalkan=("İki gözü aynı yanda olan yassı bir dip balığı.","A flat bottom-dwelling fish with both eyes on one side.","Un poisson plat de fond, les deux yeux du même côté."))
BG['granyoz']=(BG['granyoz'][0],"A silvery fish that can grow very large.","Un poisson argenté qui peut atteindre une très grande taille.")
for k,ad,la,n in SP:
 p('yavru-'+k,'urun',tuple(a+b for a,b in zip(sl[k],('-yavrusu','-juveniles','-juveniles'))),(ad[0]+' yavrusu',ad[1]+' juveniles','Juvéniles de '+ad[2].lower()),
 ("Kemiklialan'daki kuluçkahanemizde üretilir, sevkiyat boyuna gelince karadan ya da denizden canlı teslim edilir.","Produced at our Kemiklialan hatchery and delivered live by road or sea once they reach delivery size.","Produits dans notre écloserie de Kemiklialan et livrés vivants par route ou par mer une fois la taille atteinte."),suru=0,foto=YF[k],video=YV.get(k,()),eski=YE[k],kucuk=dict(cipura='v-cipura-yavru',levrek='levrek-yavru',granyoz='granyoz-cizim',kalkan='kalkan-yavru')[k],latin=la)
 p('buyuk-'+k,'urun',tuple(sl[k]),(ad[0]+(' (alyanak)' if k=='cipura' else ''),ad[1],ad[2]),BG[k],suru=n,foto=[(k,ad)],eski=BE[k],kucuk=k,latin=la)
p('video','tek',('videolar','videos','videos'),('Videolar','Videos','Vidéos'),("Tesisimiz havadan, balıklarımız su altından.","Our facility from the air, our fish from under water.","Notre site vu du ciel, nos poissons sous l’eau."),'v-tesis-2',video=[('2019/08/WhatsApp-Video-2019-08-15-at-17.30.39.mp4','v-tesis-1',0,("Tesisimiz havadan","Our facility from the air","Notre site vu du ciel")),('2019/08/drone1.mp4','v-tesis-2',0,("Kuluçkahane ve deniz","The hatchery and the sea","L’écloserie et la mer")),*AV['cipura'],*AV['levrek'],*YV['cipura'],*YV['levrek'],*YV['kalkan'],*P['gemi']['video']],eski=('videolar','en/videos','fr/videos-2'))
p('iletisim','tek',('iletisim','contact','contact'),('İletişim','Contact','Contact'),("Yavru siparişi ve teklif için bize ulaşın.","Get in touch for juvenile orders and quotes.","Contactez-nous pour vos commandes et devis."),'tir-2',eski=('iletisim','en/contact','fr/nous-contacter'))
# --- arayüz metinleri ---------------------------------------------------------
U=dict(hak=('Hakkımızda','About us','À propos'),aku=('Akuakültür','Aquaculture','Aquaculture'),urun=('Ürünlerimiz','Products','Produits'),kul=('Kuluçkahane','Hatchery','Écloserie'),yem=('Canlı yem','Live feed','Proies vivantes'),bak=('Büyütme ve araştırma','Growing and research','Élevage et recherche'),sev=('Sevkiyat','Delivery','Expédition'),tumu=('Tümünü görün','See all','Tout voir'),ana=('Ana sayfa','Home','Accueil'),menu=('Menü','Menu','Menu'),kapat=('Kapat','Close','Fermer'),once=('Önceki','Previous','Précédent'),sonra=('Sonraki','Next','Suivant'),basa=('Başa dön','Back to top','Haut de page'),atla=('İçeriğe geç','Skip to content','Aller au contenu'),teklif=('Teklif isteyin','Request a quote','Demander un devis'),yavrular=('Yavru','Juveniles','Juvéniles'),buyukler=('Büyük boy','Full size','Adultes'),
 arazi=('tesis arazisi','site area','superficie du site'),kapali=('kapalı üretim alanı','indoor production area','surface de production'),kap=('lisanslı yıllık yavru kapasitesi','licensed juveniles per year','juvéniles autorisés par an'),yil=('kuruluş yılı','founded','année de création'),
 genel=('Genel ve ihracat','General and export','Général et export'),kmud=('Kuluçkahane müdürü','Hatchery manager','Responsable de l’écloserie'),umud=('Üretim müdürü','Production manager','Responsable de production'),adres=('Adres','Address','Adresse'),faks=('Faks','Fax','Fax'),tel=('Telefon','Phone','Téléphone'),harita=('Haritada açın','Open in maps','Ouvrir la carte'))
MAPS='https://www.google.com/maps/search/?api=1&amp;query=%C4%B0da+G%C4%B1da+Kemiklialan+Lapseki'
E=lambda s:html.escape(s,quote=True).replace('&#x27;','’')
def yol(k,l):  # siteye göre adres
 d='' if l=='tr' else l+'/'
 return d+('index.html' if k=='ana' else P[k]['slug'][L.index(l)]+'.html')
def cikti(l,k,baslik,acik,govde,suru=False,foto=None):
 i=L.index(l);R='' if l=='tr' else '../';u=lambda x:U[x][i]
 h=lambda x:os.path.relpath(yol(x,l),os.path.dirname(yol('ana',l)) or '.')
 cur=lambda x:' aria-current="page"' if x==k else ''
 a=lambda x:f'<a href="{h(x)}"{cur(x)}>{E(P[x]["ad"][i])}</a>'
 G=lambda g:[x for x in P if P[x]['grup']==g]
 kol=''.join(f'<div><b>{E(u(t))}</b>'+''.join(a(x) for x in G('aku') if P[x]['alt']==t)+'</div>' for t in('kul','yem','bak','sev'))
 uk=''.join(f'<div><b>{E(u(b))}</b>'+''.join(a(x) for x in G('urun') if x.startswith(t))+'</div>' for b,t in(('yavrular','yavru-'),('buyukler','buyuk-')))
 grp=lambda b,ic,c='',v='':f'<div class="grp{c}"><button aria-expanded="false">{E(u(b))}</button><div class="alt{v}">{ic}</div></div>'
 gr=P[k]['grup'] if k in P else ''
 bu=lambda g:' bu' if gr==g or k==g else ''
 menu=grp('hak','<div>'+''.join(a(x) for x in G('hak'))+'</div>',bu('hak'))+grp('aku',kol+f'<div><b>{E(P["aku"]["ad"][i])}</b><a href="{h("aku")}"{cur("aku")}>{E(u("tumu"))}</a></div>',bu('aku'),' genis')+grp('urun',uk+f'<div><b>{E(P["urun"]["ad"][i])}</b><a href="{h("urun")}"{cur("urun")}>{E(u("tumu"))}</a></div>',bu('urun'),' genis')+a('video')+a('iletisim')
 dil=''.join(f'<a href="{R}{yol(k,x)}" lang="{x}" hreflang="{x}"'+(' aria-current="true"' if x==l else '')+f'>{x.upper()}</a>' for x in L)
 hl=''.join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{yol(k,x).replace("index.html","")}">\n' for x in L)
 fo=f'''<footer><div class="harita"><div><b>İda Gıda A.Ş.</b><p>Kemiklialan Köyü, 17800<br>Lapseki, Çanakkale</p><a href="tel:+902865226416">+90 286 522 64 16</a><a href="mailto:info@idagida.com.tr">info@idagida.com.tr</a></div>
<div><b>{E(u('hak'))}</b>{''.join(a(x) for x in G('hak'))}</div><div><b>{E(u('aku'))}</b><a href="{h('aku')}">{E(u('tumu'))}</a>{a('larva')}{a('buyutme')}{a('lab')}{a('arge')}{a('toprak')}</div><div><b>{E(u('urun'))}</b>{''.join(a(x) for x in G('urun') if x.startswith('buyuk-'))}<a href="{h('urun')}">{E(u('tumu'))}</a></div><div><b>{E(u('sev'))}</b>{a('shavuz')}{a('tir')}{a('gemi')}{a('video')}{a('iletisim')}</div></div>
<div class="son"><span>İda Gıda Tarımsal Üretim İç ve Dış Pazarlama A.Ş.</span><a href="#top">{E(u('basa'))}</a></div></footer>'''
 t=f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<title>{E(baslik)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{E(acik)}">
<meta name="theme-color" content="#0c0a35">
<link rel="canonical" href="{SITE}{yol(k,l).replace('index.html','')}">
{hl}<meta property="og:title" content="{E(baslik)}">
<meta property="og:description" content="{E(acik)}">
<meta property="og:image" content="{SITE}ida-dosyalar/{foto or 'tesis'}.jpg">
<link rel="icon" href="{R}ida-dosyalar/logo.png">
<link rel="preload" href="{R}ida-dosyalar/a1.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}ida-dosyalar/stil.css">
</head>
<body id="top">
<a class="skip" href="#icerik">{E(u('atla'))}</a>
{'<canvas id="sea" aria-hidden="true"></canvas>' if suru else ''}
<header id="hd"><a class="logo" href="{h('ana')}"><img src="{R}ida-dosyalar/logo.png" alt="" width="58" height="58"><span>İda Gıda</span></a>
<nav class="ana" id="menu" aria-label="{E(u('menu'))}">{menu}</nav>
<div class="lang">{dil}</div>
<button id="mbtn" aria-expanded="false" aria-controls="menu" data-ac="{E(u('menu'))}" data-kapat="{E(u('kapat'))}">{E(u('menu'))}</button></header>
<main id="icerik">
{govde}
</main>
{fo}
<script src="{R}ida-dosyalar/site.js"></script>{f'<script src="{R}ida-dosyalar/suru.js"></script>' if suru else ''}
</body></html>
'''
 f=os.path.join(ROOT,yol(k,l));os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(t)
def resim(R,n,alt,buyut=True,lazy=True):
 im=f'<img src="{R}ida-dosyalar/{n}.jpg" alt="{E(alt)}"'+(' loading="lazy"' if lazy else '')+'>'
 return f'<a href="{R}ida-dosyalar/{n}.jpg" data-foto>{im}</a>' if buyut else im
SIRA=[x for x in P if P[x]['grup'] in('hak','aku','urun')]
def sayfa(k,l):
 d=P[k];i=L.index(l);R='' if l=='tr' else '../';u=lambda x:U[x][i];h=lambda x:os.path.basename(yol(x,l));ad=d['ad'][i];gi=d['giris'][i]
 ust=dict(hak=u('hak'),aku=f'<a href="{h("aku")}">{E(u("aku"))}</a>',urun=f'<a href="{h("urun")}">{E(u("urun"))}</a>').get(d['grup'],'')
 yl=f'<p class="yol"><a href="index.html">{E(u("ana"))}</a>{" / "+ust if ust else ""}</p>'
 lat=f'<i lang="la">{d["latin"]}</i>' if d.get('latin') else ''
 if d['suru'] is not None:g=f'<section class="sp" data-s="{d["suru"]}"><div class="yazi">{yl}<h1>{E(ad)}</h1>{lat}<p class="on">{E(gi)}</p></div></section>\n'
 else:g=f'<section class="kapak">{resim(R,d["kapak"],"",False,False)}{yl}<h1>{E(ad)}</h1>'+(f'<p class="on">{E(gi)}</p>' if gi else '')+'</section>\n'
 ic=''
 if d.get('metin'):ic+=f'<div class="metin"><h2>{E(ad if k!="sirket" else "İda Gıda A.Ş.")}</h2><div>'+''.join(f'<p>{E(x)}</p>' for x in d['metin'][i])+'</div></div>'
 if d.get('rakam'):
  s=lambda n:n if l!='en' else n.replace('.',',')
  ic+='<dl class="rakam">'+''.join(f'<div><dt>{E(u(a))}</dt><dd>{b}</dd></div>' for a,b in(('kap',s('39.000.000')),('arazi',s('30.000')+' m²'),('kapali',s('7.000')+' m²'),('yil','1997')))+'</dl>'
 fo=d['foto']
 if k in('aku','urun'):
  for t in(('kul','yem','bak','sev') if k=='aku' else('yavru-','buyuk-')):
   b=u(t) if k=='aku' else u('yavrular' if t=='yavru-' else 'buyukler')
   xs=[x for x in P if P[x]['grup']==k and (P[x].get('alt')==t if k=='aku' else x.startswith(t))]
   ic+=f'<div><h2>{E(b)}</h2><div class="kart" style="margin-top:26px">'+''.join(f'<a href="{h(x)}">{resim(R,P[x].get("kucuk") or P[x]["kapak"],"",False)}<h3>{E(P[x]["ad"][i])}</h3></a>' for x in xs)+'</div></div>'
 elif fo:ic+=f'<div class="gal{" tek" if len(fo)==1 else ""}">'+''.join(f'<figure>{resim(R,n,c[i])}<figcaption>{E(c[i])}</figcaption></figure>' for n,c in fo)+'</div>'
 if d['video']:
  tek=len(d['video'])==1
  ic+=f'<div class="gal{" tek" if tek else ""}">'+''.join(f'<figure{" class=dik" if v[2] and tek else ""}><video controls preload="none" playsinline poster="{R}ida-dosyalar/{v[1]}.jpg" src="{VID}{v[0]}"></video><figcaption>{E(v[3][i])}</figcaption></figure>' for v in d['video'])+'</div>'
 if d.get('belge'):ic+='<div class="belge">'+''.join(f'<figure>{resim(R,n,a[i])}<h3>{E(a[i])}</h3><figcaption style="padding-top:6px">{E(b[i])}</figcaption></figure>' for n,a,b in d['belge'])+'</div>'
 for a,b,fs in d.get('haber',()):ic+=f'<article class="haber"><h2>{E(a[i])}</h2><p>{E(b[i])}</p><div class="gal{" tek" if len(fs)==1 else ""}">'+''.join(f'<figure>{resim(R,n,a[i])}</figure>' for n in fs)+'</div></article>'
 if k=='iletisim':ic+=ILET(l)+f'<iframe title="{E(u("harita"))}" loading="lazy" src="https://www.google.com/maps?q=%C4%B0da+G%C4%B1da+Kemiklialan+Lapseki+%C3%87anakkale&amp;z=13&amp;hl={l}&amp;output=embed"></iframe><p><a class="btn" href="{MAPS}">{E(u("harita"))}</a></p>'
 g+=f'<div class="ic">{ic}</div>\n'
 if k in SIRA:
  n=SIRA.index(k);o,s=SIRA[n-1],SIRA[(n+1)%len(SIRA)]
  g+=f'<div class="devam"><a href="{h(o)}">{E(u("once"))}<strong>{E(P[o]["ad"][i])}</strong></a><a href="{h(s)}">{E(u("sonra"))}<strong>{E(P[s]["ad"][i])}</strong></a></div>'
 cikti(l,k,f'{ad} | İda Gıda',gi or d['metin'][i][0][:155] if (gi or d.get('metin')) else f'İda Gıda, {ad}',g,d['suru'] is not None,d['kapak'] or d.get('kucuk'))
def ILET(l,c='ilet'):
 u=lambda x:E(U[x][L.index(l)])
 return f'''<dl class="{c}"><div><dt>{u('tel')}</dt><dd><a href="tel:+902865226416">+90 286 522 64 16</a><br>{u('faks')}: +90 286 522 64 19</dd></div><div><dt>{u('genel')}</dt><dd>Ulaş Sidar<br><a href="tel:+905335631317">+90 533 563 13 17</a><br><a href="mailto:info@idagida.com.tr">info@idagida.com.tr</a></dd></div>
<div><dt>{u('kmud')}</dt><dd><a href="mailto:ismail@idagida.com.tr">ismail@idagida.com.tr</a></dd></div><div><dt>{u('umud')}</dt><dd><a href="mailto:bulent@idagida.com.tr">bulent@idagida.com.tr</a></dd></div>
<div><dt>{u('adres')}</dt><dd>İda Gıda A.Ş.<br>Kemiklialan Köyü, 17800 Lapseki, Çanakkale, Türkiye</dd></div></dl>'''
exec(open(os.path.join(ROOT,'_kaynak/ana.py')).read())
for l in L:
 ana(l)
 for k in P:sayfa(k,l)
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{yol(k,l).replace("index.html","")}</loc></url>\n' for k in['ana',*P] for l in L)+'</urlset>\n')
json.dump({o.strip('/'):yol(k,l) for k in P for l,o in zip(L,P[k]['eski'] or ()) if o}|{'en/homepage':'en/','fr/page-daccueil':'fr/'},open(os.path.join(ROOT,'_kaynak/eski-adresler.json'),'w'),indent=1,ensure_ascii=False)
print(len(P)*3+3,'sayfa')
