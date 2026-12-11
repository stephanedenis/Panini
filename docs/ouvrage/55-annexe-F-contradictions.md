# Annexe F — Recensement des contradictions entre sources

Cette annexe recense les contradictions repérées entre les sources du projet. Elle est
**sélective**, non exhaustive : le dépouillement intégral a relevé plus de **300 tensions
documentaires**, dont la plupart sont des incohérences de détail (comptes d'items, numérotations
doublées, renvois de section erronés). Seules sont retenues ici celles qui **affectent la lecture
des résultats, la datation ou l'attribution**.

Chaque entrée indique : la contradiction, les deux valeurs ou énoncés en présence, la source, et
l'effet sur la lecture de l'ouvrage.

**Marqueurs d'effet :** 🔴 affecte un résultat publié — 🟠 affecte la datation ou l'attribution —
🟡 incohérence documentaire sans effet sur les résultats.

---

## F.1 Contradictions affectant les résultats

### F.1.1 La loi dépend de l'instrument (résolue par mesure)

🔴 **Le résultat principal du projet n'est pas une propriété du monde mais de l'outillage qui l'a
produit.**

| Signature | R² |
|---|---|
| stockée (outillage v2xx-v3xx) | **0,898** |
| moderne (pipeline de septembre 2026) | **0,089** |

**Sources** : `2026-09-08.md` ; `refondation_h0_moderne_v1.json`.
**Effet** : l'ouvrage traite H₀ comme un instrument, non comme une découverte (chapitres 15 et 17).
**Note** : ce n'est pas une « contradiction entre sources » au sens ordinaire — c'est une
contradiction entre un résultat et sa réplication, **établie par le projet lui-même**.

### F.1.2 La valeur de R² de §271 est contradictoire dans le même fichier

🔴 Le fichier `nipada_v271_revalidation_v19.json` porte deux valeurs de R² total : **0,475115**
dans un champ racine, et **−0,111497** dans le champ `r2_total`. La première correspond exactement
au R² du §272 (fichier `nipada_v272_revalidation_v20.json`), ce qui suggère une référence de
comparaison mal étiquetée.

**Sources** : `nipada_v271_revalidation_v19.json` ; `nipada_v272_revalidation_v20.json` ;
`2026-05-07.md` (README annonçant « §271 grec R² = 0,4751 »).
**Effet** : l'ouvrage signale la valeur comme ambiguë `(?)` en Annexe D.2.1. **Le signe du R² est
en jeu** — un R² négatif signifie un modèle pire que la moyenne.

### F.1.3 Le rapport de falsification n'a pas été corrigé après la découverte d'un artefact

🔴 Sept paires auto-référentielles d'Aristote (garde `nid_b == nid_a` manquante) figurent dans les
459 paires intra-tradition de §334. Le §349 les retire le 24 mai et obtient **0,907849** sur
648 paires au lieu de **0,909139** sur 655. Le rapport publié `RAPPORT_FALSIFICATION_NIPADA_v1.0.md`
n'a **jamais été corrigé**.

**Sources** : `2026-05-23.md:796` ; `2026-05-24.md:764-773` ; `nipada_v349_revalidation_v35.json`.
**Effet** : l'ouvrage publie les deux valeurs et signale la non-correction (chapitre 7, Annexe D).
L'écart (0,00129) est sous le seuil de stabilité déclaré (0,002), mais un document de référence
qui ne suit pas son propre artefact est un défaut de procédure.

### F.1.4 Deux fichiers de la famille §231 portent des R² hors de la distribution

🔴 Vingt-quatre fichiers de la famille §231 donnent des R² entre 0,024 et 0,190. Deux autres —
`…v226.json` (0,7092) et `…v237-fusion.json` (**0,8309**) — portent des valeurs trois à cinq fois
supérieures. La lecture directe du second établit que **0,8309 porte sur 6 textes et 10 paires**,
tandis que le corpus fusionné (81 textes) donne **0,1701**.

**Sources** : `nipada_v231_revalidation_v237-fusion.json` (structure du fichier) ;
`2026-05-02.md:240` (le journal commente 0,0688 et Δ = −0,0788, non 0,8309).
**Effet** : l'ouvrage documente le mécanisme en Annexe D.2.0. **Un lecteur qui ouvre les artefacts
sans lire leur structure citera 0,8309 comme un résultat.**

### F.1.5 La « section des références » pèse 2,4 % du total et donne R² = 0,32

🔴 La section §334c — 16 paires sur 655 — porte sur les 10 textes de référence moderne, qui sont
précisément ceux qui testent la portée du modèle hors du corpus de calibration philosophique. Son
R² est de **0,323987**. Le rapport publie le total de 0,909139 sans commenter cette section.

**Sources** : `nipada_v334_revalidation_v35.json` ; `CRITIQUE_NIPADA_2026-07-14.md` (problème n° 2).
**Effet** : la critique a qualifié ce point de « manipulation métrique ». **La post-analyse du
projet n'y a apporté aucune réponse** — c'est le seul des sept problèmes resté sans traitement
(chapitre 12).

### F.1.6 Les validations croisées de mai sont optimistes d'un ordre de grandeur

🔴 La mesure de septembre établit que la validation croisée **par paires** donne un R² d'environ
**0,44** là où la validation **hors échantillon par textes** donne **0,03 à 0,07** — un facteur de
7 à 15. Or toutes les validations croisées de mai (V_OPT v3, V_OPT v4, k-fold de §211 et §213)
étaient **par paires**.

**Sources** : `2026-09-08.md` (« les CV par paires ~0,44 étaient optimistes : ils mélangent les
composantes ») ; `2026-04-30.md:208-219` ; `2026-05-01.md:235-241`.
**Effet** : l'ouvrage signale (chapitre 15) que les protocoles de validation de mai étaient
structurellement optimistes, sans que cela invalide mécaniquement leurs résultats.

### F.1.7 V_OPT v2 domine puis s'effondre

🔴 Le triplet `(0,80 / 0,50 / 0,0001)` « domine tous les strata » le 27 avril (R² = 0,1354,
soit ×1,38 à ×1,93), puis donne R² = **0,0003** (p = 0,6645) le 30 avril et disparaît.

**Sources** : `2026-04-27.md:488-505` ; `2026-04-30.md:110-116` ;
`nipada_v209_revalidation_v_opt_v2.json`.
**Effet** : l'ouvrage classe cette calibration en `[Fa]` (chapitre 6). Une calibration qui domine
uniformément puis s'effondre en trois jours est un ajustement, non une découverte.

### F.1.8 Deux valeurs incompatibles pour la même calibration V_OPT v3

🔴 Le §210b donne R² = **0,0343** ; le §213 donne, pour « V_OPT v3 (référence) », R²_full =
**0,0226**. Le corpus a changé entre les deux (v208 → v212f), mais le libellé « référence » laisse
croire à une mesure identique.

**Sources** : `2026-04-30.md:182` ; `2026-05-01.md:237`.

### F.1.9 La sémantique des poids est inversée entre deux sections

🔴 Le §206c définit l'arête de canal comme un **coût additif** `−log(w)` : `w = 0,50` → coût
≈ 0,69. Le §213 conclut que les connexions indirectes doivent être **fortement pénalisées** avec
`w_indirect = 1,0` contre `w_direct = 0,1` — c'est-à-dire que **le plus grand poids produit le
meilleur R²**, ce qui suppose un **gain** et non un coût.

**Sources** : `2026-04-29.md:16` ; `2026-05-01.md:243`.
**Effet** : les deux conventions ne sont jamais réconciliées dans le corpus. La direction du
raisonnement sur les poids est donc ambiguë.

### F.1.10 Le canal `translation` compte 13 arêtes sur 26 112

🟠 Le §197 mesure que les arêtes de type `translation` sont **deux fois plus porteuses** par arête
que les arêtes `direct` (μΔ = −0,00145 contre −0,00068), et toute l'argumentation sur les
traditions orientales repose sur ce canal. Le §215 mesure la distribution réelle : `direct`
14 649 (56,1 %), `indirect` 11 450 (43,8 %), **`translation` 13 (0,05 %)**.

**Sources** : `2026-04-27.md:252-256` ; `2026-05-01.md:119-123`.
**Effet** : l'ouvrage relève (chapitre 6) que le canal philologiquement le plus intéressant est
celui qui existe le moins.

### F.1.11 Le record de 0,8231 est invalidé le lendemain par le projet

🔴 Le 5 mai, le scan combinatoire atteint **R² = 0,8231** sur 990 paires (k = 9), qualifié de
RECORD. Le 6 mai, le journal déclare **v15r « artefact »**, le résultat dû à une « surconnexion du
graphe », et abandonne le §259 au profit de la reconstruction du corpus v260.

**Sources** : `2026-05-05.md` ; `2026-05-06.md:7-9`.
**Effet** : l'ouvrage cite ce cycle comme un exemple de discipline — mais aussi comme la
démonstration que le critère de sélection produisait des artefacts acceptés.

### F.1.12 Le critère de choix k = 9 contredit le tableau

🟡 Le journal affiche un R² supérieur pour k = 15 (0,8261) à celui de k = 9 (0,8231) et retient
néanmoins k = 9, pour préserver « n ≥ 1 000 paires ». Or le n obtenu est **990** — sous le seuil.

**Sources** : `2026-05-05.md:96`.

### F.1.13 Le seuil d'acceptation Δ > +0,01 contredit les interdits d'avril

🔴 Le 26 avril, le projet écrit deux interdits : « Pas de cherry-picking : on ne RETIRE PAS ces
3 œuvres pour gonfler R² » et « NE PAS subdiviser les œuvres existantes pour gonfler n
artificiellement ». Le sprint ISO de mai retire **96 nœuds** et réduit le nombre de paires de
**8 800 à 655**, chaque retrait étant accepté sur le seul critère Δ R² > +0,01.

**Sources** : `2026-04-26.md:601` et `:994` ; `REPRISE_v1.0.0-alpha.md` ; Annexe D.2.
**Effet** : c'est la contradiction la plus lourde du corpus — **le projet a enfreint une règle
qu'il s'était lui-même donnée deux semaines plus tôt**, sans le signaler. L'ouvrage la relève au
chapitre 4 et au chapitre 7.

### F.1.14 La liste `NEVER_ISO` révèle ce que l'optimisation voulait supprimer

🔴 L'optimisation gloutonne voulait retirer du corpus Zadeh, Kleene, Łukasiewicz, Zhuangzi,
Turing, Nāgārjuna, le Dhammapada, le Brahma Sūtra, Platon (*Phédon*, *Lois*) et Aristote
(*De l'âme*) — c'est-à-dire les fondateurs de la logique moderne et les grandes figures
orientales. Une liste `NEVER_ISO` a dû être maintenue **à la main** pour l'en empêcher.

**Sources** : `REPRISE_v1.0.0-alpha.md` (liste complète avec les Δ).
**Effet** : l'ouvrage y voit le diagnostic le plus clair du critère de sélection (chapitre 7).

### F.1.15 Le §336 montre qu'ajouter un texte légitime dégrade R²

🔴 Ajouter `zhuangzi_giles_en` — un texte chinois parfaitement légitime — **dégrade** le R² de
**−0,5062**.

**Sources** : `REPRISE_v1.0.0-alpha.md` §336.
**Effet** : le critère de sélection est en tension directe avec la représentativité du corpus.

### F.1.16 Le 0 % WER est simultanément critère de succès et artefact admis

🔴 Le 15 juillet : « le noyau est prêt pour la production ». Le 8 septembre : le 0 % WER
« **ne doit PAS être lu** comme une démonstration de restitution par opérateurs autoportés ».

**Sources** : `2026-07-15.md:516` ; `2026-09-08.md:159-164`.
**Effet** : l'ouvrage requalifie le WER = 0 en contrôle de compilation (chapitres 10 et 17).

### F.1.17 La synthèse par SAT-solver n'est pas celle du pipeline

🔴 Le §868 affirme que le DTP est « **synthétisé par SAT-solver** ». La vérification directe du
code établit que `compile()` (voie E2E) est **glouton** : « deux voies coexistent
(compiler/compute) ». Le 48/48 est donc mesuré sur la **voie gloutonne**.

**Sources** : `2026-07-14.md` (post-analyse) ; `VERIFICATION_FONDATIONS_PAR_NIVEAUX_v0.1.md` ;
`2026-08-29.md` (« DISCREPANCE »).
**Effet** : l'ouvrage traite cette divergence code/récit comme un `[Fa]` (chapitres 10, 12, 14).

### F.1.18 Le R² officiel est à la fois critère de porte et propriété obsolète

🔴 Le même journal du 8 septembre valide la porte G3 par le R² = 0,909139 et établit, cent lignes
plus loin, que ce R² est « une propriété de l'outillage v2xx-v3xx ».

**Sources** : `2026-09-08.md` (porte G3 puis diagnostic de dérive).
**Effet** : l'ouvrage distingue **reproductibilité** et **validité** (chapitre 17).

### F.1.19 Cinq verdicts successifs sur H₀′ en une seule journée

🟠 0,090 → « aucune loi ne ressurgit » ; 0,319 → « la loi RESSUSCITE » ; OOS 0,030 → **REJETÉ** ;
0,445 → « loi analytique » ; OOS 0,068 → **REJETÉ**.

**Sources** : `2026-09-08.md` et `2026-09-09.md`.
**Effet** : l'ouvrage restitue les cinq étapes (chapitre 15) — elles illustrent à la fois la
persévérance et le risque de conclure avant le test hors échantillon.

### F.1.20 Deux verdicts opposés sur la métrique Hellinger

🟡 L'axe M la rejette pour §334 (R²_H = 0,8776 contre 0,909139) et, sur la signature **moderne**
en 14 dimensions, Hellinger fait **mieux** que L2 (0,226 contre 0,124).

**Sources** : `2026-09-08.md` (axes L & M) ; `PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md` §3.
**Effet** : l'ouvrage signale ce que le projet ne relève pas — le théorème de Čencov s'applique à
la signature moderne et pas à la signature historique, indice que celle-ci n'était peut-être pas
une distribution de probabilité au sens requis.

### F.1.21 Le résultat « technique R2 » change de verdict dans le même journal

🟠 D'abord **INDÉTERMINÉ** (« les 21 articles ne contiennent que métadonnées + abstract »), puis
**18/18 WER = 0** après ré-acquisition depuis ar5iv.

**Sources** : `2026-09-08.md` (deux compléments successifs).

### F.1.22 σ = 1,000 présenté comme un succès après l'avertissement inverse

🔴 Le §884 présente σ = 1,000 pour le latin et l'arabe comme des succès. Or le §865 du même mois
avait averti que « le σ élevé n'est **PAS** un signe de qualité mais un artefact du petit nombre
de jetons ».

**Sources** : `2026-07-15.md` (§884) ; `2026-07-14.md` (§865).

### F.1.23 Quatre tables de σ incompatibles en 48 heures

🔴 Le σ du français vaut 0,258 → 0,258 → **0,071** ; celui de l'allemand 0,175 → **0,081**.

**Sources** : `2026-07-14.md` (deux tables) ; `2026-07-15.md` (deux tables).
**Effet** : les mesures de qualité multilingue de juillet ne sont pas reproductibles d'une table
à l'autre ; l'ouvrage ne les utilise donc qu'avec réserve (chapitre 11).

### F.1.24 « 15/15 langues » compare des dispositifs incomparables

🔴 Le résultat « 15 langues sur 15 produisent des signatures différenciées » compare des lexiques
de 2 995 entrées (allemand) à **5 mots** (japonais) et **10 caractères** (chinois).

**Sources** : `2026-07-14.md` (table par langue).

---

## F.2 Contradictions de datation et d'attribution

### F.2.1 « v35 » désigne deux objets

🔴 Le nom « v35 » désigne à la fois le **graphe de falsification** (1 753 nœuds, R² = 0,909139) et
une **base** à R² = 0,010083. Le facteur sur la mesure est d'environ **90**.

**Sources** : `s527:56-59` ; `2026-09-08.md:60`.
**Effet** : la critique du 14 juillet a été accusée d'avoir « sous-estimé l'avancement » en
décrivant un graphe de 1 750 nœuds — alors qu'elle décrivait correctement **l'un des deux**
objets. L'ouvrage renverse l'attribution (chapitre 12).

### F.2.2 Le fichier `20250119` est daté d'une session de septembre 2025

🟠 `JOURNAL_SESSION_GEOMETRIE_DHATU_20250119.md` porte en en-tête « 19 Janvier 2025 » et décrit la
même session que `JOURNAL_SESSION_GEOMETRIE_DHATU_20250919.md`, avec le même commit `30916a2`.

**Sources** : les deux fichiers.
**Effet** : traité comme une **seule** session dans l'ouvrage (chapitre 1).

### F.2.3 Le journal du 7 septembre 2025 est une rétrospective rédigée en mai 2026

🟠 Le fichier `2025-09-07.md` se déclare lui-même rédigé en mai 2026 et déclare couvrir
septembre 2025 – avril 2026. **Les théories qu'il annonce pour avril 2026 (Leibniz, Gödel,
Spencer-Brown, Łukasiewicz, Zadeh, V14) sont absentes de tous les journaux de 2025** — vérifié par
recherche plein texte.

**Sources** : `2025-09-07.md:1-7` ; vérification plein texte sur les 14 fichiers de 2025.
**Effet** : l'ouvrage distingue systématiquement la **date du fait** de la **date de rédaction**
(chapitre 1). Il s'agit de la correction la plus importante apportée à la lecture du corpus.

### F.2.4 Le fichier du 24 avril couvre deux jours, celui du 27 avril deux sessions, celui du 2 mai plusieurs jours

🟠 `2026-04-24.md` contient §98-§100 dont les commits sont datés du 25. `2026-04-27.md` couvre au
moins deux continuations (§195-§198 puis §199-§202) et se trompe sur sa propre longueur (« ≈700 »
puis « ≈900 » lignes pour un fichier de 819). `2026-05-02.md` couvre plusieurs journées.

**Sources** : les trois fichiers ; `2026-04-27.md:364`, `:635`.

### F.2.5 La greffe du 2026-05-01 est un changement de machine

🟠 Le fichier `2026-05-01.md` couvre deux environnements d'exécution distincts (session machine A,
puis « Reprise v0.4.0-α (cette machine) » avec le sous-module `research` non initialisé et les
données lues depuis `../Panini-Research/`).

**Sources** : `2026-05-01.md:1-62` puis `:66-73`.

### F.2.6 Le 26 juillet est un journal vide

🟠 `2026-07-26.md` compte 15 lignes et porte la mention « À faire : `[À déterminer]` ». Il est
inséré **exactement à la charnière** entre le §900 et la bascule d'infrastructure d'août.

### F.2.7 Le « trou noir » des phases 18 à 34

🟠 Trois systèmes de numérotation « Phase » non reliés coexistent, et les phases 18 à 34 sont
déclarées « non comblables ».

**Sources** : `2026-02-19-hauru-experiment-registry.md:22-43`.
**Effet** : la mention « Phase » **réapparaît** pour qualifier les 94 commits de juin-juillet 2026,
ce qui reconstitue le problème que la dépréciation de février avait résolu.

### F.2.8 Le rapport de session Panksepp est daté de septembre, le rétrospectif de décembre

🟠 `RAPPORT_SESSION_MIGRATION_FEEL_PANKSEPP_20250928.md` se date du 28 septembre 2025 ;
`2025-09-07.md:120` situe la même migration en décembre 2025.

### F.2.9 Le §271 est titré « grec R² = 0,4751 » dans le README, mais l'artefact donne −0,111497

🔴 Voir F.1.2. Le résumé du README et l'artefact divergent **de signe**.

**Sources** : `research/docs/journal-de-bord/README.md` ; `nipada_v271_revalidation_v19.json`.

---

## F.3 Contradictions internes du contenu théorique

### F.3.1 Deux concepts partagent le code 210

🔴 `RÉCURSION` et `CAUSALITÉ` reçoivent tous deux la valeur **210**, ce qui contredit l'exigence
d'unicité de la factorisation revendiquée et l'invariant bijectif `mask_product`. L'erreur n'est
**jamais commentée** dans le corpus.

**Sources** : `2026-04-22.md:274` ; `2026-04-23.md:270`.

### F.3.2 L'argument de parité mod 4 est faux

🟡 « 21 ≡ 3 (mod 4) » — en réalité 21 ≡ **1**. La même phrase reconnaît que 21 et 35 valent tous
deux 3, ce qui ruine l'argument.

**Sources** : `2026-04-22.md:1818`.

### F.3.3 « 210 tient sur un byte et demi »

🟡 210 < 256 : il tient sur **un** octet.

**Sources** : `2026-04-22.md:1814`.

### F.3.4 La factorisation de l'opérateur ⊗ est fausse

🔴 Le journal donne `2310 × 2002 = 4624620 = 2²·3·5·7²·11²·13`. Or 2310² = **2²·3²·5²·7²·11²** :
les exposants de 3, 5 et 11 sont faux, et la description « triple doublure (ÊTRE/ORIENTATION/
SUJET) » sous-estime les premiers réellement doublés. **Les valeurs numériques du tableau sont
exactes ; leur description ne l'est pas.**

**Sources** : `2026-04-25.md:185`, `:197-209`.

### F.3.5 Le nombre d'atomes oscille entre 34, 36 et 37

🟠 Le vocabulaire de la période février-avril 2026 est décrit comme « 34 atomes universels », mais
un fichier isolé n'en couvre que 21 ou 30, et deux passages du journal chinois disent « 36 » puis
« 37 ». Aucune réconciliation.

**Sources** : `2026-02-22-hauru-zh-opencc-mur-mandarin.md:79`, `:147` ; `2026-02-20-hauru-v44.md:88`.

### F.3.6 Le plafond à 8 change de statut trois fois

🟠 Algébrique (§6, via Cayley-Dickson et Hurwitz) → « plafond Hurwitz » (§15) → **empirique**
(§17, après falsification). Les sections §15 et §69.4 continuent de citer Hurwitz comme fondement
après la falsification.

**Sources** : `2026-04-22.md:251`, `:430`, `:506-515`.

### F.3.7 ORIENTATION : atome, propriété, puis atome

🟠 §7 l'instaure 4ᵉ atome « irréductible » ; §10 affirme qu'« ORIENTATION n'est pas un primitif
séparé » ; §15 le rétablit via Peirce. La contradiction n'est jamais relevée.

**Sources** : `2026-04-22.md:277`, `:333`, `:417`.

### F.3.8 Le statut du zéro est révisé trois fois dans la même journée

🟠 Exclu → frontière → « générateur actif » (via le *Ma* japonais) → niveau Ω (via Tarski). Les
trois positions coexistent dans le document.

**Sources** : `2026-04-22.md:478`, `:538`, `:798`, `:1043`.

### F.3.9 « Nécessité convergente » contredit par « convention lisible »

🟠 §69.1 affirme que les quatre atomes sont une « nécessité convergente » ; §69.3, quelques pages
plus loin, reconnaît que « le seul choix non-trivial est ÊTRE = 2 ; les trois autres sont une
convention lisible ».

**Sources** : `2026-04-22.md:1804` et `:1857-1859`.

### F.3.10 Le §97 valide un classifieur, non la théorie

🔴 Le gain de +44,4 points (de 53,2 % à 97,6 %) provient du remplacement des prototypes synthétisés
par des prototypes calculés sur le corpus, dans une régression logistique à 395 dimensions
entraînée sur 630 phrases étiquetées. **Rien, dans cette expérience, ne teste les atomes.**

**Sources** : `2026-04-24.md:1218` ; fiche S3 §9.
**Effet** : l'ouvrage souligne (chapitre 5) que le chiffre le plus spectaculaire du mois d'avril ne
teste pas ce que le projet croit qu'il teste.

### F.3.11 La « définition » échoue à 0 % parce que la caractéristique n'existe pas dans ces langues

🔴 La détection de la « définition » repose sur la **copule** (`est la`, `is the`, `ist die`), qui
est une construction indo-européenne. Sur les langues où la prédication nominale se fait par
juxtaposition — arabe, russe, japonais, hindi — la caractéristique n'a rien à détecter : R² = 0 %.

**Sources** : `2026-04-24.md:1327` (expérience [B]) ; `:1580`.
**Effet** : l'ouvrage en fait la meilleure leçon épistémologique du mois d'avril (chapitre 5).

### F.3.12 Trois bornes supérieures coexistent sans arbitrage

🔴 98,5 % (« plafond théorique », §99) ; **99 %** (objectif de roadmap) ; **96,58 % ± 0,84**
(borne empirique, §119).

**Sources** : `2026-04-24.md:1407`, `:2146` ; `2026-04-25.md:864`.

### F.3.13 118 phrases sur 980 ont une marge de décision inférieure à 0,40

🔴 La précision annoncée repose donc, pour 12 % du corpus, sur des prédictions à peine décidées.
Le journal le consigne ; l'ouvrage le reprend.

**Sources** : `2026-04-25.md:864`.

### F.3.14 L'opérateur ⊗ donne le même résultat pour tous les auteurs

🔴 Les trois auteurs testés — Pāṇini, Platon, Borges — produisent **le même entier**. Un opérateur
dont le résultat est indépendant de son argument n'est pas un opérateur de contextualisation. Le
journal ne le commente pas.

**Sources** : `2026-04-25.md:195`.

### F.3.15 La dimension « isomorphisme » échoue à 26,7 % sur le seul test réel

🔴 Sur les 30 énoncés de Penrose, la reconnaissance d'**isomorphisme** obtient 26,7 % alors que
toutes les autres dimensions dépassent 96 %. Or la reconnaissance d'analogies structurelles est la
justification de toute la convergence philosophique du projet.

**Sources** : `2026-04-25.md:1038`.

### F.3.16 L'opération de définition « résout les sens axiomatiques irréductibles » puis échoue

🟡 Le catalogue v2 est présenté comme « résolvant les sens axiomatiques irréductibles » ; le §652
mesure une saturation des bigrammes à 89 % et le §767 une couverture de pipeline bloquée à 9,3 %.

**Sources** : `2026-06-01.md:635` ; `2026-07-02.md:182-188` ; `2026-07-08.md:151-153`.

### F.3.17 La sonorité est revendiquée et mise en défaut sept fois

🔴 Le noyau formel a dû être corrigé **sept fois** en deux jours sur des questions de sonorité :
substitution d'indice, `infer(#i)`, `nf` non pleine, `eval` ne ré-évaluant pas les ι-réductions,
`eval(fst/snd)`, corps de définitions non vérifiés, indices de `listrec`/`erec`.

**Sources** : `2026-09-10.md`.
**Effet** : l'ouvrage présente ces corrections comme la preuve que la validation croisée fonctionne
**et** comme la raison pour laquelle la sonorité n'est pas établie (chapitre 16).

### F.3.18 La « preuve de concept » est déclarée conclue alors que quatre jalons sont incomplets

🔴 Le §« preuve de concept CIC conclue » est déclaré `[Ac]` alors que J3 (ordre total de ℝ), J4
(négation de ℝ), J5 (η de ⊤) et J6 (certification de l'extraction) restent incomplets.

**Sources** : `2026-09-10.md:114-117` ; `git log -1` (13 septembre : J4 en cours).
**Effet** : l'ouvrage distingue l'achèvement du **squelette doctrinal** de l'achèvement des
mathématiques (chapitre 16).

### F.3.19 `sorts.py` n'est pas branché

🟠 Un module de typage many-sorted existe mais n'est pas connecté au noyau.

**Sources** : fiche S15, tensions.

### F.3.20 Le piège `classify_channel` reste présent dans le code

🔴 La fonction qui classe les canaux teste `"direct" in low` avant `"indirect" in low` — or
`"indirect"` contient `"direct"`. Le bug est **documenté dans la note de passation** et **non
corrigé**, au motif qu'il « reflète le script officiel §270 ».

**Sources** : `REPRISE_v0.9.0-alpha.md` et `REPRISE_v1.0.0-alpha.md` (encadré « PIÈGE CRITIQUE ») ;
`NIPADA_VULGARISATION.md:500`, `:726`.
**Effet** : **un résultat — la classification des canaux — repose sur une fonction erronée.**

---

## F.4 Contradictions de méthode

### F.4.1 La circularité est reconnue six fois et jamais traitée

🟠 Le projet formule l'objection de circularité :
(1) le 26 avril, en posant l'hypothèse « auteur = trace de ses sources » ;
(2) le 30 avril, après l'inférence de 25 932 arêtes ;
(3) le 2 mai, quand le §214 découvre que le R² provient de deux traditions sur trois ;
(4) le 14 juillet, comme problème n° 3 de la critique ;
(5) le 28 août, dans la révision des journaux ;
(6) le 9 septembre, en classant le graphe comme « NIPADA, description ».
**L'annotation indépendante annoncée n'a jamais été faite.**

**Sources** : `2026-04-26.md:380-400` ; `2026-04-30.md:156-162` ; `2026-05-01.md:272-279` ;
`CRITIQUE_NIPADA_2026-07-14.md` ; `DOCUMENT_DE_CONTEXTE_v3.0.md:137`.

### F.4.2 Le projet a « 260/260 tests » introuvable

🟡 Le compte de 260 tests attribué à la période du 23-31 mai est **introuvable** dans les
journaux ; l'échelle observée est 60 → 152 → 187 → 198 → 338 → 381 → 410 → 432 → 522 → 537 → 561.

**Sources** : fiche S7 §9.

### F.4.3 94 commits sans documentation narrative

🔴 Les commits de juin-juillet 2026 portant la mention « Phase » — soit environ **94 commits** —
n'ont produit **aucune entrée narrative** de journal, malgré le crochet `pre-commit` qui garantit
l'existence d'un journal. C'est la lacune documentaire la plus importante du corpus.

**Sources** : `CRITIQUE_NIPADA_2026-07-14.md` (post-analyse).

### F.4.4 Les sections §373 à §381 sont absentes

🟠 On saute de §372e (29 mai) à §382 (30 mai), alors que le §382 se réfère à « v381 / graphe
Phase 012 ».

### F.4.5 « V_OPT v8 » sans v7 accepté

🟠 Le §339 décrit la publication comme fondée sur « V_OPT v8 ». Or le dernier V_OPT **accepté** est
**v6** ; le v7 a été neutre deux fois.

**Sources** : `2026-05-23.md:956` ; `2026-05-22.md:840`, `:1040`.

### F.4.6 Deux artefacts distincts nommés « v21 »

🟠 Le §276 (23 915 arêtes, densification, REJETÉ) et le §297b (23 285 arêtes, extension, ACCEPTÉ)
portent tous deux le nom « graphe v21 ».

### F.4.7 Trois numérotations d'arêtes pour le même graphe

🟠 **19 951** (fichier de revalidation §334), **19 975** (v336/v36), **19 967** (v35, confirmé par
comptage direct).

### F.4.8 « 95 composantes » et « 95 communautés Louvain » présentés comme deux résultats

🟠 La coïncidence suggère une confusion : une détection de communautés sur un graphe à 95
composantes retourne trivialement les composantes.

**Sources** : `s526:63` vs `:96-103`.

### F.4.9 Quatre valeurs de σ pour le même français

🔴 Voir F.1.23.

### F.4.10 « Tous les items de préparation sont faits » puis « 3 rounds de blocage »

🟠 Le 29 août, les items de préparation sont déclarés complets ; le 8 septembre, l'axe A et M2 sont
déclarés bloqués « pour le 3ᵉ round consécutif ».

### F.4.11 Les métriques de 2025 sont classées « non vérifiées » et jamais recontrôlées

🟠 La règle du 21 avril 2026 impose de ne retenir que ce qui est vérifiable dans le code ou les
artefacts, et le document de vision classe les métriques de 2025 générées par agents comme
« non vérifiées par défaut ». **Aucun recontrôle n'a été effectué.**

**Sources** : `DOCUMENT_DE_CONTEXTE_v3.0.md:144` ; `DOCUMENT_DE_CONTEXTE_v2.0.md:125`.

### F.4.12 Le document de contexte fondateur est perdu

🟠 Le 28 août, le projet constate que son document de vision original n'a jamais été archivé et le
réécrit de mémoire.

**Sources** : `2026-08-29.md` (« document de contexte original perdu (jamais archivé) »).

### F.4.13 Le lien canonique de l'architecture est cassé

🟡 Les documents renvoient à `docs/ARCHITECTURE_NOYAU_NIPADA_v2.0.md`, mais le fichier se trouve
sous `research/docs/`. **Aucune des dix sources citées ne donne le chemin correct.**

### F.4.24 Quatorze journaux cités par l'index du module *filesystem* ont disparu

🟠 L'`INDEX.md` du gisement `modules/core/filesystem/Copilotage/journal/` référence **79 journaux**
dont **14 n'existent plus** : huit journaux d'août et septembre 2025, et quatre de février et
avril 2026. Les liens sont morts ; seul le résumé inscrit dans l'index subsiste.

**Sources** : `modules/core/filesystem/Copilotage/journal/INDEX.md` ; inventaire de l'Annexe A §A.5.
**Effet** : pour ces quatorze sessions, l'ouvrage ne dispose que d'un résumé d'index, non du
journal. C'est une perte documentaire réelle, distincte du « journal vide » du 26 juillet.

### F.4.25 Cinq journaux de même nom ont des contenus différents selon le gisement

🔴 Les fichiers `2026-05-05`, `2026-07-26`, `2026-07-31`, `2026-09-08` et `README.md` existent à la
fois dans `docs/journal-de-bord/` (hub) et dans `research/docs/journal-de-bord/`, **avec des
contenus différents**. Dix autres homonymes sont des duplications strictes (vérification md5 sur
les quinze paires).

**Sources** : Annexe A §A.5 (vérification `md5sum` sur les 15 paires).
**Effet** : les fiches d'extraction n'ont dépouillé **qu'une** version de chaque homonyme. L'ouvrage
a utilisé les valeurs du hub pour les §258-§259 (5 mai) et celles du laboratoire pour juillet et
septembre. **Aucune conséquence connue sur les résultats**, mais le fait est signalé : une même
date peut désigner deux récits.

### F.4.26 Les gisements hub et laboratoire sont complémentaires, non redondants

🟠 Pour les journaux d'avril-mai 2026, `docs/journal-de-bord/` et
`research/docs/journal-de-bord/` se recouvrent **partiellement**. Certaines dates n'existent que
dans l'un : les 28 avril, 3 mai et 4 mai 2026 **seulement** dans le laboratoire ; les 6, 7, 11, 12
et 19 mai 2026 **seulement** dans le hub. **Aucune source unique ne couvre la chronologie
complète.**

**Sources** : Annexe A §A.5.
**Effet** : c'est la raison pour laquelle l'ouvrage a dépouillé les quatre gisements, et non un
seul. Un lecteur qui ne consulterait que le hub manquerait le 4 mai — c'est-à-dire la journée qui
contient « le premier résultat positif » du projet selon l'index du laboratoire.

### F.4.27 Les jours du 30 août et du 1ᵉʳ septembre 2025 sont un trou absolu

🟠 Le gisement du module *filesystem* s'arrête au 13 avril 2026 et comporte des pauses annoncées
par le projet lui-même (~2 mois entre septembre et novembre 2025, ~3 mois entre novembre 2025 et
février 2026), plus un saut de 38 jours entre le 6 mars et le 13 avril 2026.

**Sources** : Annexe A §A.5.

### F.4.28 Trois trous documentaires majeurs en juillet-septembre 2026

🟠 Après une chaîne continue du 22 avril au 9 juin 2026, l'inventaire établit trois interruptions :
**16-25 juillet** (10 jours), **1ᵉʳ-27 août** (27 jours) et **1ᵉʳ-6 septembre** (7 jours).

**Sources** : Annexe A §A.5.
**Effet** : les deux premiers trous encadrent précisément la période de la critique interne et de
la refondation doctrinale. Le troisième précède de deux jours la mesure décisive du 8 septembre.

### F.4.29 Les notes de passation sont datées à l'envers

🟡 `REPRISE_v0.9.0-alpha.md` porte la date du 24 mai 2026 et `REPRISE_v1.0.0-alpha.md` celle du
23 mai 2026 : **l'ordre des versions est inverse de l'ordre des dates**.

**Sources** : Annexe A §A.5.
**Effet** : la lecture des notes de passation dans l'ordre des versions donne une chronologie
fausse. L'ouvrage suit l'ordre des dates.

### F.4.14 La fenêtre annoncée « round N/50 » est dépassée jusqu'au round 58

🟡 Les entrées de journal sont titrées « round N/50 » et atteignent le **round 58** sans révision
de la fenêtre.

### F.4.15 Le fichier `2026-09-10.md` place son « état final » au milieu

🟡 La section « État en fin de session » (« 960 passed, 3 skipped, aucune régression ») se trouve
**physiquement au milieu** du fichier, qui atteint ensuite 1 047 tests.

### F.4.16 `ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md` se contredit et est tronqué

🟡 Le document affirme aux lignes 20-22 que les couches sont « du même système », puis aux lignes
82-92 qu'il s'agit de « produits différents » ; sa section 1 s'interrompt en pleine phrase
(ligne 94).

### F.4.17 Deux tolérances incompatibles au test T5

🟡 La spécification fixe le seuil de rejet à −0,005 puis à −0,02, laissant une zone sans verdict.

### F.4.18 Le test décisif T2 est mal posé

🔴 La spécification fait porter la loi de Tracy-Widom sur les résidus de `d_lex`, alors que
Tracy-Widom régit l'**énergie**. Le test décisif est donc **ininterprétable tel qu'écrit**. La
correction n'arrive qu'en aval.

**Sources** : `SPEC_EXPERIMENTALE_ALPHA_2_3_v0.1.md` ; `PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md:63`.

### F.4.19 Le noyau a deux définitions sous le même mot

🔴 Le mot « noyau » a désigné successivement : un vocabulaire d'atomes, un graphe encyclopédique,
un pipeline d'analyse, et une loi corrélationnelle. **La clarification noyau / couche descriptive
n'arrive qu'en septembre 2026.**

**Sources** : `ARCHITECTURE_NOYAU_NIPADA_v1.0.md` (définit par liste d'artefacts) vs `v2.0.md`
(définit théoriquement).

### F.4.20 « V14 immuable » est abrogée onze jours après avoir été énoncée

🔴 La doctrine v2.0 (28 août) pose une « règle d'or 8 » déclarant les primitives immuables ; la
v3.0 (9 septembre) l'abroge.

**Sources** : `DOCUMENT_DE_CONTEXTE_v2.0.md` ; `DOCUMENT_DE_CONTEXTE_v3.0.md` §4.

### F.4.21 Pāṇini est retiré du noyau et conservé dans le nom

🟠 Le document v3.0 range Pāṇini et les dhātu dans les « exploitations », hors du noyau, tout en
nommant le projet d'après lui et ses atomes des *dhātu*. La tension n'est pas relevée.

### F.4.22 La « table de convergence » est une preuve puis une contrainte

🟠 Le 22 avril, cinquante systèmes philosophiques et culturels viennent **confirmer** le choix des
atomes, et Ramsey `R(3,3) = 6` est invoqué comme argument décisif. Le 9 septembre, ces mêmes
convergences deviennent des **contraintes d'adéquation**.

### F.4.23 La revendication d'anteriorité est retirée

🟠 Septembre 2025 : « territoire vierge », « fenêtre de priorité 6-12 mois ». Août 2026 :
« originalité plausible, non certifiée », avec une règle interne « jamais *nous sommes les
premiers* ».

---

## F.5 Synthèse

| Effet | Nombre de contradictions retenues |
|---|---:|
| 🔴 affecte un résultat publié | **25** |
| 🟠 affecte la datation ou l'attribution | **22** |
| 🟡 incohérence documentaire | **12** |
| **Total** | **59** |

**Trois contradictions dominent toutes les autres**, et il faut les nommer :

**F.1.1** — la loi principale dépend de l'instrument de mesure (0,898 contre 0,089).
**F.1.13** — le projet a enfreint, en mai, les interdits anti-*p-hacking* qu'il avait posés en avril.
**F.4.1** — la circularité graphe ↔ signature a été reconnue six fois et jamais traitée.

Les autres contradictions sont pour la plupart des **conséquences documentaires** de ces trois-là :
un projet qui optimise un critère sur son propre instrument produit nécessairement des comptes
instables, des versions homonymes et des rapports qui ne suivent pas leurs artefacts.
