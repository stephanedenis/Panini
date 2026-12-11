# FICHE — Théories formelles et mathématiques du programme α = 2/3 (bloc du 2026-08-28/29)

Périmètre : les **sept documents de doctrine formelle** de `research/philosophy-theory/`. Gabarit : `docs/ouvrage/_staging/README.md` (sections 0, 1, 2, 4, 5, 6, 7, 9, 10). **Écart assumé** : section 2 détaillée **en une sous-section par formalisme**.
**Statuts** : **P** prouvé dans la littérature citée · **M** mesuré en interne · **T** prédit, non testé au moment du document · **I** infirmé par un test ultérieur (« aval », hors périmètre) · **H** analogie heuristique ou cadre interprétatif · **X** indéterminé / non mesurable.
**Abréviations** (toutes dans `research/philosophy-theory/`) : `v0.1` `v0.2` `v0.3` = les trois `THEORIE_*` ; `SPEC` = `SPEC_EXPERIMENTALE_ALPHA_2_3_v0.1.md` ; `SPEC_R2` = `SPEC_R2_CORPUS_DIVERS_v0.1.md` ; `ANALYSE` = `ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md` ; `AUDIT` = `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md` ; `PORTEFEUILLE` = `PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md` (aval).
**Chemins** : les chemins relatifs des documents (`nipada/…`, `data/…`) sont enracinés au **sous-module `research/`** (vérifié).

---

## 0. Identité de session

| Fichier dépouillé | Lignes | Date portée | Nature |
|---|---:|---|---|
| `THEORIE_ALPHA_2_3_ET_PONTS_v0.1.md` | 227 | 2026-08-28 | Théorie, « aucune exécution requise » (`:4`) ; Propositions I–V, P1–P5 ; répond à la critique interne du **14/07/26** (`:5`, `:12`) |
| `THEORIE_DERIVATION_ALPHA_2_3_v0.2.md` | 138 | 2026-08-28 | Théorie — dérivation de la Prop. I (polymère, KPZ, fBm ; limitations `:131-134`) |
| `THEORIE_FAISCEAUX_ET_FIBRATION_v0.3.md` | 138 | 2026-08-28 | Théorie — formalisation de la Prop. III (préfaisceau, fibration, Fermeture, H¹) |
| `SPEC_EXPERIMENTALE_ALPHA_2_3_v0.1.md` | 201 | 2026-08-28 | Spécification « prête à exécuter » (T1–T8, décisions `:184-197`) |
| `SPEC_R2_CORPUS_DIVERS_v0.1.md` | 90 | 2026-08-28 | Spécification Porte 3 (corpus, protocole, registre vide `:76-86`) |
| `ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md` | 232 | **2026-04-21** (révisé le 21/04) | Audit transversal `research/`, `modules/core/filesystem/`, `docs/`, `copilotage/knowledge/` (`:5`) |
| `AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md` | 44 | 2026-08-29 | Audit d'originalité par composant (8 composants) |

**Datation** — (1) périmètre **hétérogène** : six fichiers du 28–29/08/2026, mais `ANALYSE` est du **21 avril 2026** et ne touche aucun formalisme α = 2/3 (§9.1) ; (2) **datation rétroactive** : `SPEC_R2:5` insère une note du **2026-09-09** dans un fichier daté du 28/08, remplaçant la vision de référence (contexte **v3.0** ≠ v2.0) et le critère de sortie (**fidélité générative sans copie de tokens** ≠ restitution identique), alors que le corps teste toujours **WER = 0** ; (3) **session ≠ exécution** : documents « rédigés sans exécution de code (hôte Termux) » (`v0.1:227`) ; (4) **commits cités : 1** — `60d4186` (`ANALYSE:134`, `:150`) ; les cinq documents théorie/spec ne citent que des **sections de journaux** externes (§74, §271, §317-§318, §329-§330, §334-§336, §338-§339, §343, §349, §366, §526-§527, §703, §712, §816, §826, §864-865), non vérifiables ici.

---

## 1. Fil chronologique dense

Format : `date | doc. | intent | décision | chiffre | verdict | commit`.

| Date | Doc. | Intent | Décision / contenu | Chiffres | Verdict | Commit |
|---|---|---|---|---|---|---|
| 21/04 | `ANALYSE` | Révision de la base théorique | 3 « incohérences » recadrées en **faux problèmes** ; 4 problèmes réels (A terminologie, B documentation, C formulation, D épistémique) | `60d4186` ; 3 branches Panini-FS incohérentes ; `"couverture_estimee": "59.3%"` non mesuré | **NEUTRE** — A/B majeurs, C/D modérés (`:205-212`) | `60d4186` |
| 28/08 | `v0.1` | Répondre à la critique du 14/07 (α ajusté, écart cadre↔code) | 5 propositions : I KPZ/polymère, II Čencov, III Fermeture = rigidité de faisceau, IV Éléments-Mères→{2,3,5,7}, V compacité ⇒ α < 1 | α = 0.67 (plateau 0.65–0.70) ; R² = 0.909139 ; d_lex ≤ √2 ; ω_V14 = 13 082 547 408 856 533 030 | **NEUTRE** (« à soumettre à l'auteur », `:227`) | — |
| 28/08 | `v0.2` | « Dérivation propre » de 2/3 ; séparer établi / conjecturé / heuristique | Polymère quenched ; identités KPZ ; fBm H = 2/3 en rivale ; 4 limitations | ζ = 2/3 ; ΔF ~ L^{1/3} ; z = 3/2 ; β_spectral = 1/3 | **NEUTRE** | — |
| 28/08 | `v0.3` | Rendre opératoire le vocabulaire « faisceaux » | Préfaisceau F ; fibration π : E → V ; Fermeture = section extrémale ; 95 composantes = H¹ ≠ 0 | v35 : 1753 nœuds / 19 951 arêtes ; betweenness PIVOT_CHINESE 0.133, carvaka_fragments 0.105 ; prédiction T7 ratio > 1.5 | **NEUTRE** (« à valider empiriquement », `:133`) | — |
| 28/08 | `SPEC` | Rendre P1–P5, Prop. II et III exécutables | 8 tests à verdict binaire, seuils fixés **avant** résultat ; graphe v35 gelé | γ = 2/3 (accepté si ∈ [0.55, 0.78]) ; skew +0.29 ; α ± 0.02 ; R²_H ≥ 0.904 ; ratio > 1.5 ; γ_e = 1/3 | **PRÊTE — non exécutée sur Termux** (`:4`) | — |
| 28/08 | `SPEC_R2` | Restitution sans perte hors philosophie (Porte 3) | 24 textes (6 technique, 14 fiction, oral/presse à sourcer) ; 3 extraits ≈ 5 000 mots ; **H₀ hors périmètre** | 53 textes Gutenberg, 2 269 textes, 21 articles de maths (comptes revérifiés) ; cible WER = 0 ; référence 48/48 | **PRÊTE — registre vide** | — |
| 29/08 | `AUDIT` | Vérifier l'originalité par composant | 8 verdicts « précédé / proche / partiel / non trouvé » | H₀ ❌ non trouvé ; KPZ-langage ❌ non trouvé ; reconstruction sans perte ⚠️ partiel | **briques précédées, combinaison non trouvée, originalité non certifiée** (`:28-33`) | — |

**Aval (vérifié, pour situer les statuts)** : les huit tests ont été exécutés et consignés (`PORTEFEUILLE:106-134`) ; un auto-test **synthétique** (« 6/8 CONFIRMÉ » : L1 γ = 0.71, L2 KPZ, L4 ±0.011, L5 ratio 2.6, M1 R²_H = 0.96) figure dans `research/docs/journal-de-bord/2026-08-29.md:97` — sur données **générées**, non réelles. Deux corrections y apparaissent : **T2 redéfini comme test d'énergie** (`:63`) et **PCA des déplacements** promue test L6/T9 (`:72`).

---

## 2. Registre des théories

**29 entrées** : F1 loi mesurée · F2–F4 physique statistique · F5–F6 lois limites · F7–F10 géométrie de l'information · F11–F16 topologie et faisceaux · F17–F18 structures internes · F19–F22 analogies et ponts · F23 protocole de mesure · F24–F29 veille bibliographique. Rubriques : **Déf./orig.** (définition + auteur/date) · **Fonct.** · **Tests** (prédictions + test qui les décide) · **Statut** · **Rep.** (1re mention → formulation clé).

### 2.1 F1 — H₀′ : `d_lex ∝ d_topo^α`, α = 0.67

**Déf./orig.** : « H₀′ : d_lex ∝ d_topo^α, avec α = 0.67 » (plateau 0.65–0.70, §318, 22/05/26), R² = 0.909139 (§334), graphe v35, 655 paires (`v0.1:11`) ; version fibration `d_FR(p_u,p_v) ≈ C·d_topo(u,v)^{2/3}` (`v0.3:61`) ; aucune origine externe — la critique interne du 14/07 la dit « **hyperparamètre ajusté**, pas une prédiction théorique » (`v0.1:12`). **Fonct.** : objet à expliquer (Prop. I), condition de cohérence de la fibration (Prop. III) ; jamais critère de sortie. **Tests** : P1/T1 `std(d_lex | d_topo = d) ~ d^γ`, accepté si **γ ∈ [0.55, 0.78]** (`SPEC:51`) ; P4/T4 α stable à ±0.02, falsifiée si dérive > 0.05 (`SPEC:116`). **Statut** : **M** (valeur), **T** (mécanisme) ; aval L1 **INDÉTERMINÉ** (γ ≈ 0.18, intercept 0.074 ⇒ « pas de pur power-law sur la gamme », `PORTEFEUILLE:115`), L4 **INFIRMÉ** au sens spec (`:118`). **Rep.** : `v0.1:11` → `v0.3:61`.

### 2.2 F2 — Classe d'universalité KPZ 1+1

**Déf./orig.** : `α_KPZ = 1/2`, `β = 1/3`, `z = 3/2`, identité **`α_KPZ + z = 2`**, `β = α_KPZ/z` ; polymère : `w(L) ~ L^{1/z} = L^{2/3}`, `ΔF(L) ~ L^{1/3}` ; `d_lex(L) ≡ w(L)` ⇒ **α = ζ = 2/3** (Kardar–Parisi–Zhang **1986** ; Huse–Henley 1985 ; Imbrie–Spencer 1988). **Fonct.** : fournir le mécanisme (« pourquoi 2/3 et pas 1/2 ou 1 », `v0.2:67-81`) ; `1/α = 3/2 = z_KPZ` réinterprète la « dimension fractale ≈ 1.5 » du journal (`v0.1:56`). **Tests** : T2 décisif, T3, T4, T8 (`std(−log similarité V14 | d) ~ d^{γ_e}`, γ_e = 1/3). **Statut** : **P** externe / **H** au transfert — établi (log-gamma, Wishart/BNP : Borodin–Corwin, Seppäläinen), « **à log près** » pour bruit indépendant (Imbrie–Spencer), conjecturé universel (`v0.2:58-61`) ; aval L2 **INDÉTERMINÉ** (skew +0.387, γ_e ≈ 0.44). **Rep.** : `v0.1:36` → `v0.2:38-54`.

### 2.3 F3 — Polymère dirigé en milieu aléatoire, désordre *quenched*

**Déf./orig.** : coordonnée « temps » monotone, transverse `y` fluctuante, `E(chemin) = Σ_{t=1..L} η(y(t), t)`, η = **désordre quenched** gelé (`v0.2:28-32`) ; instanciation : temps = chaîne de transmission, transverse = signature V14, désordre = biais de traducteurs 2025 (4 universaux, 24 patterns, 100 % de récurrence), ambiguïté §343, écarts lexique/genre §864-865 (`v0.1:26-32`) ; Huse–Henley 1985, Imbrie–Spencer 1988, Borodin–Corwin, Seppäläinen, Comets (`AUDIT:17`). **Fonct.** : pont ontologique — la transmission est *identifiée* à l'objet physique ; la sélectivité (le texte hérite, il ne moyenne pas) explique H > 1/2 (`v0.2:77`) ; heuristique énergie–entropie **qualitative** (`:71-73`). **Tests** : P3/T3, `α_local(d ≤ 2) ≈ 1` décroissant vers 2/3 (`SPEC:96`). **Statut** : **P** (classe) / **H** (identification) ; limitations assumées : chemins pouvant zigzaguer malgré les arêtes dirigées §271, quenched vs annealed, VOPT hétérogène (`v0.2:132-134`) ; aval L3 **INDÉTERMINÉ** (α_local **croît** 0.11 → 0.26, `PORTEFEUILLE:117`). **Rep.** : `v0.1:32` → `v0.2:30`.

### 2.4 F4 — fBm de paramètre de Hurst H = 2/3

**Déf./orig.** : `E[d_lex(L)²] ~ L^{2H}` ⇒ H = 0.67 ∈ (0.5, 1), processus **persistant** ; spectre `S(f) ~ f^{1−2H} = f^{−β}`, **β = 2H − 1 = 1/3** (« **1/3-rose** », entre blanc β = 0 et 1/f β = 1) (`v0.2:91-101`) ; **aucun auteur cité** (Mandelbrot–van Ness absent). **Fonct.** : **hypothèse rivale** au même exposant du second ordre par mécanisme gaussien mono-scaling ; le choix ne change pas « super-diffusif, sous-balistique » (`v0.1:71-73`). **Tests** : P2/T2 — asymétrie ≈ 0 et exposants q **constants** = 0.667 (`SPEC:77-80`) ; prédiction faible d'autocorrélation spectrale ≈ `f^{−1/3}` (`v0.2:103`). **Statut** : **T**, jamais départagé ; aval **INDÉTERMINÉ**. **Rep.** : `v0.1:71` → `v0.2:91-103`.

### 2.5 F5 — Tracy–Widom GUE (le discriminateur décisif)

**Déf./orig.** : « KPZ → **Tracy–Widom GUE** (asymétrie ≈ **+0.29**, queue gauche légère) ; fBm → **gaussienne** (asymétrie 0) » (`v0.1:64`) ; « **skew ≈ +0.293, kurtosis ≈ +0.165** » (`SPEC:70`) ; Tracy–Widom **1994** (`AUDIT:39`). **Fonct.** : **test décisif du mécanisme** (non de l'exposant) — seul test séparant deux formalismes donnant le même γ (`SPEC:55`, `:80`). **Tests** : skew ≈ +0.29 vs 0.00 sur bins **n ≥ 30** ; multi-scaling `⟨|r|^q⟩^{1/q} ~ d^{2/3}` pour tout q (fBm) vs dépendance en q (KPZ), q ∈ {1,2,3,4,6}. **Statut** : **T** ; **correction aval** : test **déplacé sur l'énergie** (`PORTEFEUILLE:63`), résultat skew +0.387, γ_e ≈ 0.44 ⇒ **INDÉTERMINÉ** (`:116`) ; l'auto-test synthétique « KPZ » ne porte pas sur des données. **Rep.** : `v0.1:64` → `SPEC:70`.

### 2.6 F6 — Multi-scaling / multi-fractalité

**Déf./orig.** : exposants `⟨|r|^q⟩^{1/q}` **constants en q** (fBm, mono-scaling) vs **dépendant de q** (KPZ) (`v0.1:64`, `SPEC:73-77`) ; propriété de classe, sans référence propre. **Fonct.** : second discriminateur du mécanisme. **Tests** : constant = 0.667 ⇒ fBm ; variation en q ⇒ KPZ (q ∈ {1,2,3,4,6}) — **aucun seuil de variation fixé** (§9.11). **Statut** : **T**, non exécuté. **Rep.** : `v0.1:64` → `SPEC:73-77`.

### 2.7 F7 — Simplexe Δ₁₃, compacité, nécessité de α < 1

**Déf./orig.** : `Δ₁₃ = { p ∈ [0,1]¹⁴ | Σ pᵢ = 1 }` (`v0.1:83`, `v0.3:21`) — mesures de probabilité sur 14 atomes ; argument interne greffé sur F22. **Fonct.** : **contrainte** — `d_lex ≤ √2` entre atomes purs, donc α = 1 « **impossible au-delà de d_topo ~ √2** » ; l'espace fini contient un univers infini de sens parce que la **combinatoire** explose tandis que les **distances** saturent (`v0.1:183-184`). **Tests** : signatures **creuses** (atomes à 0.0, « très fréquentes en V14 ») — Hellinger les traite correctement, L2 « se comporte mal » (`:95`) ⇒ entrée de T5/T6. **Statut** : **P** (topologique) + **H**. **Rep.** : `v0.1:81` → `:183`.

### 2.8 F8 — Métrique de Fisher–Rao et théorème de Čencov

**Déf./orig.** : « **Théorème de Čencov (1972)** : sur l'espace des mesures de probabilité d'un ensemble fini, la **métrique de Fisher** est — à une constante près — l'**unique** métrique riemannienne invariante sous les morphismes préservant les statistiques suffisantes (congruences de Markov) » (`v0.1:87`) ; `d_FR(p,q) = 2·arccos(Σᵢ √(pᵢ qᵢ))` — distance sphérique sur la sphère unité de ℝ¹⁴ via la carte racine-carrée (`:93`). **Fonct.** : métrique de d_lex (`:110`) et de la **fibre** (`v0.3:54`) ; orthogonalité « pourquoi 2/3 » (processus) / « comment mesurer » (Čencov) (`v0.1:105-108`). **Tests** : T5 — « **R² ≥ 0.909139** », adoption si `R²_H ≥ 0.909139 − 0.005`, rejet si dégradation > 0.02 (`SPEC:137`) ; T6 **décisif** — `R²(56,H) ≈ R²(14,H)` et `R²(56,L2)` en chute (`:151`). **Statut** : **P** (théorème) / **T** (application) ; aval **I** — `R²_H = 0.877643` < L2 ⇒ **L2 conservée** (M3, `PORTEFEUILLE:121-123`). **Rep.** : `v0.1:87` → `:101`.

### 2.9 F9–F10 — Hellinger et L2, le couple métrique en concurrence

**Déf./orig.** : `d_H²(p,q) = Σ(√pᵢ − √qᵢ)² = 2(1 − Σ√(pᵢqᵢ))`, « pour points proches, `d_FR ≈ 2·d_H` » (`v0.1:94`) ; L2 `d_L2² = Σ(pᵢ − qᵢ)²`, « **non invariant** sous reparamétrisation, sensible au choix de coordonnées » (`:95`) ; L2 = choix historique. **Fonct.** : Hellinger = **implémentation calculable** de Fisher–Rao (`SPEC:125-130`) ; L2 = **repoussoir**. **Tests** : T5 (≥ 0.909139) et T6 (stabilité 14 → 56), seuils `SPEC:137`, `:151`. **Statut** : **T** → **I** (Hellinger rejetée pour §334 ; nuance aval : « Hellinger > L2 sur 14-dim » sur corpus moderne, `PORTEFEUILLE:122`). **Rep.** : `v0.1:94` → `SPEC:125-133`.

### 2.10 F11 — Graphe de transmission, espace de base, d_topo VOPT

**Déf./orig.** : `G = (V,E)`, v35 = **1753 nœuds, 19 951 arêtes**, pondéré VOPT ; ouverts = sous-graphes induits (`v0.3:19`) ; `d_topo` = plus court chemin (Dijkstra, VOPT, `:55`) ; poids **direct 0.01 · translation 0.01 · indirect 1.0 · other 1.8** (`v0.1:26`), **confirmés par l'artefact officiel** ; calibration interne. **Fonct.** : **espace de base** de la fibration (`v0.3:63`) ; objet **gelé** — d'où l'exclusion de H₀ de R2 (`SPEC_R2:15`). **Tests** : T7 — **95** composantes attendues (union-find), puis `⟨|r|⟩_inter / ⟨|r|⟩_intra` (`SPEC:159-167`). **Statut** : **M** ; aval **X** — « **0 paires inter-composantes finies (655 intra)** » (`PORTEFEUILLE:119`). **Rep.** : `v0.1:26` → `v0.3:19`.

### 2.11 F12 — Le préfaisceau F des signatures

**Déf./orig.** : `F(U) = ∏_{v ∈ U} F_v`, restrictions `U ⊂ V ⇒ ρ_{V→U} : F(V) → F(U)` ; **section** = choix cohérent sur U ; fibre `F_v = Δ₁₃` (`v0.3:21-31`) ; formalisme standard, **aucun auteur cité**. **Fonct.** : « **traduction formelle** », non métaphore, de « assembler des données locales compatibles en une donnée globale » (`:11`) ; le document **refuse de conclure que c'est un faisceau** (`:33-40`) — préalable à l'obstruction. **Tests** : T7 décide de la lecture. **Statut** : **H formel** ; H¹ seulement « **si** T7 confirme » (`:134`). **Rep.** : `v0.3:25` → `:35`.

### 2.12 F13–F14 — Recollement, obstruction H¹, système local

**Déf./orig.** : « toute extension locale viole la condition de recollement global — la section sémantique sur v35 est **extrémale** […] **obstruction de recollement (H¹ ≠ 0)** » (`v0.1:135`) ; « **H¹(G, F) ≠ 0** » (`v0.3:85`) ; origine **Čech sur le nerve** (`:134`), **sans définition de H¹** ; à l'intérieur des 95 composantes F est un **système local** (`:91-92`). **Fonct.** : donner un sens mathématique à la Fermeture (`v0.1:139`). **Tests** : T7 — `⟨|r|⟩_inter/⟨|r|⟩_intra > 1.5` ⇒ lecture confirmée ; **« ≈ 1 ⇒ la décomposition en composantes n'est pas le bon découpage (à réviser) »** (`SPEC:167`) ; ponts PIVOT_CHINESE **0.133**, carvaka_fragments **0.105**. **Statut** : **H formel** non validé ; **X** (T7 non mesurable) ⇒ prédiction non falsifiée mais **privée de support empirique**. **Rep.** : `v0.1:135` → `v0.3:85`.

### 2.13 F15–F16 — Fibration métrique et « fibration à saturation »

**Déf./orig.** : espace total `E = { (v, p_v) | v ∈ V, p_v ∈ F_v }`, projection `π : E → V` ; **fibre** `F_v` en Fisher–Rao, **base** en `d_topo` (`v0.3:50-55`) ; H₀ = **loi de fibration** `d_FR(p_u,p_v) ≈ C·d_topo(u,v)^{2/3}` (`:61`) ; vocabulaire des submersions riemanniennes, sans référence citée. **Fonct.** : « le graphe est l'espace de base, le sens est la fibre » (`:63`) ; une submersion classique vérifie `d_E² ≈ d_fibre² + d_base²`, ici la relation est **fractionnaire** ⇒ « ce n'est pas une submersion standard : c'est une **fibration à saturation** » (`:67`) ; vocabulaire déclaré **non nécessaire à la falsification** (`:112`). **Tests** : aucun propre — « T7 [décide] si la lecture cohomologique est plus qu'un vocabulaire » (`:133`). **Statut** : **H**, question ouverte (L5 non mesurable). **Rep.** : `v0.1:123` → `v0.3:50-67`.

### 2.14 F17 — Fonctionnelle de cohérence J et descente discrète

**Déf./orig.** : `J(G) = 1 − R²(d_lex, d_topo(G))` (`v0.1:150`), généralisée `J(G, s)` (`v0.3:102`) ; traduction du « métabolisme informationnel » (« minimisation des contradictions par gradients de descente »). **Fonct.** : montrer que l'implémentation **est** une descente — sprint ISO §329-§334 greedy (`Δ > +0.01`), Fermeture = point critique, falsification = vérification du gradient (`:106-108`). **Tests** : le pas §334 franchit le seuil de 0.0009 (`Δ = +0.0109`, seuil `0.908251`, `decision = "ACCEPTÉ"`). **Statut** : **M** ; la version **continue** (« descente géodésique le long de la courbure ») est un **programme ouvert** (`:112`) — **aucune courbure n'est jamais définie**. **Rep.** : `v0.1:150` → `v0.3:102-108`.

### 2.15 F18 — Théorème de Fermeture (section extrémale / point critique)

**Déf./orig.** : « **Théorème de Fermeture** (§334/§339, confirmé §366 et §527) : **toute modification non triviale dégrade ou laisse neutre R² (Δ ≤ +0.01)** » (`v0.1:133`) ; F est « **extrémal** — la section globale s* […] est un **point critique de la fonctionnelle de cohérence J(s) = 1 − R²** » (`v0.3:83`) ; « vérifié trois fois » (`v0.1:205`). **Fonct.** : **contrainte** majeure — gèle v35, interdit la densification, exclut H₀ de R2. **Tests** : ISO → R² jusqu'à 0.909139 ; ADD §336 → « **Δ ≤ +0.0000 → rejeté** » ; densification (§338, §366, §527) → « **Δ < 0** » (`v0.3:77-79`). **Statut** : **M** — « théorème » mais énoncé **empirique et local** (trois familles de perturbations, un graphe à un état), une perturbation **ayant amélioré** le R² dans la même fenêtre (§9.9). **Rep.** : `v0.1:133` → `v0.3:83-85`.

### 2.16 F19 — Loi de Zipf et spectre de transmission

**Déf./orig.** : couche fréquence §703 (calibrée **0.05 → 0.138**, §712) = « **distribution stationnaire du processus de transmission** » ; loi α = 2/3 et Zipf « partageraient la même origine : le désordre corrélé du milieu » (`v0.1:185`) ; « une hiérarchie parfaitement 1/f est le cas extrême β = 1 », β = 1/3 en serait « le petit cousin » (`v0.2:103`) ; Zipf non daté, sans référence. **Fonct.** : analogie d'unification, hors du calcul de α. **Tests** : « prédiction **faible** » d'autocorrélation spectrale ≈ `f^{−1/3}`, **sans méthode ni seuil** — absent de T1–T8. **Statut** : **H** (auto-qualifiée faible), non testée. **Rep.** : `v0.1:185` → `v0.2:103`.

### 2.17 F20 — Résistance effective / commute time (alternative écartée)

**Déf./orig.** : « prédit `d_lex ~ d^{2−d_s}` ou `√(d^{2−d_s})` — ne donne 2/3 qu'avec un choix ad hoc de dimension spectrale ; moins naturel » (`v0.1:72`) ; Condamin, Bénichou, Voituriez **2007** (temps de premier passage sur graphes auto-similaires, `:222`). **Fonct.** : montrer que l'espace des explications a été balayé ; alternative **écartée par parcimonie**. **Tests** : aucun proposé contre KPZ. **Statut** : **H**, écartée — argumentée, non démontrée. **Rep.** : `v0.1:72` → `:222`.

### 2.18 F21 — PCA et dimension effective transverse (validité du 1+1)

**Déf./orig.** : « la classe KPZ **1+1** suppose une seule dimension transverse “active”. Les signatures vivent dans Δ₁₃ (14 dims) mais l'analyse PCA du projet (§74 ; **1 PC dominant**) suggère une dimension effective faible — à confirmer par une ACP des résidus (prédiction : la **première composante des déplacements porte ≳ 80 % de la variance**) » (`v0.2:131`). **Fonct.** : **condition de validité** du modèle physique — sans réduction, appliquer KPZ 1+1 à un objet 14-dimensionnel est injustifié. **Tests** : PC1 ≳ **80 %**, L6/T9 (`PORTEFEUILLE:72`). **Statut** : **T** → **I** : « **PC1 = 47.0 %** ⇒ **INFIRMÉ** — dimension transverse 1+1 non justifiée par la PCA du déplacement » (`:120`) — seule prémisse interne du modèle KPZ explicitement tombée. **Rep.** : `v0.2:131`.

### 2.19 F22 — Cartographie des 4 Éléments-Mères sur {2, 3, 5, 7}

**Déf./orig.** : **Nœud** (Dravya — substance, invariant) → **ÊTRE = 2** ; **Flux** (Kriyā — changement, action) → **ORIENTATION = 7** ; **Tension** (Guṇa — gradient, intensité) → **DIFFÉRENCE = 3** ; **Lien** (Sambandha — règle d'assemblage) → **RAPPORT = 5** (`v0.1:164-169`) ; « une tension est un gradient **orienté** → molécule DIFFÉRENCE⊗ORIENTATION = **3×7 = 21** » ; atomes suivants (11, 13, 17, 19, 23, 29, 31, 37, 41, 43), `ω_V14 = 13 082 547 408 856 533 030` ; molécules = produits (6 = EXISTENCE = 2×3 … 210 = INTÉGRATION) (`:171-175`) ; terminologie **Vaiśeṣika** — « le pont proposé est **sémantique (fonction), pas étymologique** » (`:177`). **Fonct.** : réaliser « un minimum de briques génère une complexité infinie » (`:175`). **Tests** : **aucune prédiction falsifiable** — « ⚠️ **Ce mapping est une proposition à valider par l'auteur** » (`:177`). **Statut** : **H**, classé dans les « propositions conceptuelles » (`:211`). **Rep.** : `v0.1:164` → `:177`.

### 2.20 F23 — Reconstruction sans perte déterministe (DTP) et mesure WER

**Déf./orig.** : R2 teste « le pipeline complet (**6 couches → signatures V14 → DTP → beam search**) » restituant « à l'identique (**WER = 0**) » des textes **non philosophiques**, « verdict **par domaine**, puis global » (`SPEC_R2:13`) ; référence **48/48 (0 % WER)** (`:65`) ; DTP (`LOAD/DHATU/ORDER/EMIT`) = « un **mécanisme différent** (déterministe, symbolique) » vs l'injectivité des LLM (`AUDIT:24`). **Fonct.** : **critère de sortie**, non H₀ — « Ne teste PAS : la loi H₀ sur ces textes. H₀ exige des distances topologiques dans le graphe ; le graphe v35 est gelé […]. La restitution, elle, n'a besoin d'aucun graphe — c'est exactement pourquoi elle est le critère de sortie et H₀ un instrument » (`:15`). **Tests** : WER = 0 par domaine (fiction EN, fiction FR, technique) ; 24 textes, 3 extraits ≈ **5 000 mots** ; technique = « régime **pauvre en paramètres** », fiction = « régime **riche en paramètres** » (`:18-19`) ; un échec en fiction documente le **régime descriptif** NIPADA, un échec en technique « est un signal fort sur le noyau » (`:86`). **Statut** : **T** (registre vide) ; aval R2 **✅ 3 domaines** — technique 18/18 (arXiv ar5iv), fiction EN 24/24, fiction FR 18/18, 0 % WER, oral/presse absents (`PORTEFEUILLE:132`) ; R1 partiel (339 extraits EN, `:131`). **Rep.** : `SPEC_R2:13` → `:15`.

### 2.21 F24–F29 — Veille bibliographique (précédents, adjacents, positionnement)

*Les deux verdicts négatifs ne créent pas de formalisme : ils portent sur **F1** (« H₀ : d_lex ∝ d_topo^α sur graphe de transmission culturelle » ❌ **non trouvé**, `AUDIT:16`) et **F2/F3** (« KPZ appliqué au langage / à la transmission culturelle » ❌ **non trouvé**, `:17`) ; **F28** est le pendant bibliographique de F23.*

| # | Composant | Origine citée | Verdict | `ligne` |
|---|---|---|---|---|
| F24 | Primitives sémantiques universelles (NSM) | NSM (De Gruyter) ; **Vetulani 2025** « Beyond Wierzbicka » | ✅ **précédé** ; adjacent 2025 (frontières NSM par LLM, **statistique ≠ déterministe**) | `AUDIT:12` |
| F25 | Encodage arithmétique des concepts | **Leibniz → Boole → Gödel** | ✅ **précédé** ; pas d'implémentation moderne complète trouvée | `:13` |
| F26 | Transmission culturelle quantitative | Cavalli-Sforza & Feldman **1981** ; Boyd & Richerson **1985** ; stemmatique (Lachmann, 19e) | ✅ **précédé** (sans loi de puissance) | `:14` |
| F27 | Similarité sémantique ↔ structure de graphe | IEEE TKDE **2017** ; co-citation (2020, arXiv 2025) | ✅ **proche** — « corrélation, **pas loi de puissance avec exposant** » | `:15` |
| F28 | Reconstruction sans perte **déterministe** (antériorité) | arXiv **2510.15511** (10/2025) ; Delta Compression (Zenodo) | ⚠️ **partiel — 2 travaux 2025 adjacents** | `:18` |
| F29 | Implémentations « sémantique universelle » | **symthaea-core** (Rust, HDC) | ⚠️ **adjacent** (vectoriel ≠ atomique) | `:19` |

**Verdict global** : « les briques sont largement précédées […]. **La combinaison n'est pas trouvée** : la loi d_lex ∝ d_topo^α sur un graphe de transmission culturelle, avec KPZ comme mécanisme et la reconstruction sans perte déterministe comme critère de sortie » (`AUDIT:30-31`) ; positionnement : « combinaison non trouvée […] distinguée explicitement de (a) NSM statistique, (b) injectivité LLM, (c) similarité de graphes bibliométriques » (`:33`) ; règle « **jamais “nous sommes les premiers”** » (`:44`) ; sur F2/F3 : « notre contribution est l'**application à la transmission culturelle**, pas la théorie » (`:25`). Restent : Scholar/ACL/arXiv par mots-clés exacts, examen de symthaea-core, **vérification des citations** (Wierzbicka 1972/1996, Cavalli-Sforza 1981, Boyd-Richerson 1985, KPZ 1986, Comets, Imbrie-Spencer 1988, Čencov 1972, Tracy-Widom 1994) (`:37-40`).

### 2.22 Contrôle négatif — formalismes attendus mais **non convoqués**

| Formalisme attendu | Présence dans les 7 fichiers | Conséquence |
|---|---|---|
| Catégories, foncteurs, colimites | **aucune occurrence** | recollement traité en préfaisceaux, jamais en langage catégorique |
| Connexion (géométrique), holonomie, torsion | **aucune occurrence** (« connexion » = « lien avec Zipf ») | transport parallèle jamais mobilisé, malgré la fibration |
| Courbure | **2 occurrences, citations du cadre** (`v0.1:158`, `v0.3:112`) | aucune définition ni calcul ; « descente le long de la courbure » = programme **ouvert** |
| Gödel (incomplétude) | **1 occurrence bibliographique** (Leibniz→Boole→Gödel, `AUDIT:13`) | aucune incomplétude ni décidabilité invoquée |
| « Graphe d'information » | **aucune occurrence** | l'objet est le **graphe de transmission** (v35) |

---

## 4. Résultats empiriques (chiffres exacts)

Le bloc **n'exécute rien** : les chiffres sont des mesures de mai 2026 reprises comme données. Contrôle direct de `research/nipada/falsification/nipada_v334_revalidation_v35.json` (801 octets, 13 clés) : contient bien `0.909139`, `0.67` et les poids VOPT. Lignes « aval » : `PORTEFEUILLE:106-134`.

| Mesure | Valeur | Contexte | Source |
|---|---|---|---|
| Exposant H₀′ ; R² | **α = 0.67** (plateau 0.65–0.70) ; **0.909139** | 655 paires, corpus v334, graphe v35 (§318/§334) | `v0.1:11` ; artefact `"alpha"`, `results.r2_334_total` |
| Baseline ; seuil ; Δ | **0.898251** ; **0.908251** ; **+0.0109** (`decision: "ACCEPTÉ"`) | §333 → §334, Δ exigé > +0.01 | artefact `baseline_r2`, `threshold`, `delta_vs_baseline` |
| Iso-nœuds retirés | **2** : `apastamba_dharmasutra`, `sutrakrtanga` | §334 | artefact `iso_nodes` |
| Décomposition du R² | **0.886587** (n = **459**) · **0.901374** (n = **180**) · **0.323987** (n = **16**) · total **0.909139** (n = **655**) | corpus actif **114** = 104 traditions + 10 références | artefact `results` |
| Graphe ; poids VOPT | **1753 nœuds, 19 951 arêtes** ; **0.01 / 0.01 / 1.0 / 1.8** (direct, translation, indirect, other) | graphe gelé | `v0.3:19`, `v0.1:26` ; artefact `graph_stats`, `vopt` |
| Univers combinatoire | `ω_V14 = 13 082 547 408 856 533 030` ; molécule **21 = 3 × 7** | 4 atomes-mères → 14 → molécules | `v0.1:173-174` |
| Fréquence ; « stabilité » | **0.05 → 0.138** ; **0.909139 → 0.907849** (le R² **diminue**) | §703/§712 ; §349 | `v0.1:185`, `:59` |
| Composantes ; ponts | **95** ; PIVOT_CHINESE **0.133**, carvaka_fragments **0.105** | §526 | `v0.1:139`, `v0.3:92` |
| Compacité | **d_lex ≤ √2** | simplexe [0,1]¹⁴ | `v0.1:183` |
| KPZ ; Tracy–Widom | **1/2 · 1/3 · 3/2**, identité **α + z = 2** ; **skew ≈ +0.293, kurtosis ≈ +0.165** | classe 1+1 ; résidus par bin (n ≥ 30) | `v0.2:40-44`, `SPEC:70` |
| Seuils T1–T8 | γ ∈ [0.55, 0.78] · α ± 0.02 (falsifié si > 0.05) · R²_H ≥ 0.904 · R²(56,H) ≈ R²(14,H) · ratio > 1.5 · γ_e = 1/3 | fixés avant exécution | `SPEC:51`, `:116`, `:137`, `:151`, `:167`, `:177` |
| PCA ; ressources R2 | **PC1 ≳ 80 %** ; **53** textes Gutenberg · **2 269** textes · **21** articles de maths (revérifiés) ; référence **48/48 (0 % WER)** | `v0.2:131` ; `research/data/…` ; corpus philosophique | `SPEC_R2:27-29`, `:65` |
| **Aval L1 / L2 / L3** | γ ≈ **0.18** (log-quantiles) et **−0.03** (int), intercept **0.074** · skew **+0.387**, γ_e ≈ **0.44** · α_local **0.11 → 0.26**, α_aff ≈ **0.82** | 655 paires §334 | `PORTEFEUILLE:115-117` |
| **Aval L4 / L5 / L6** | α brut **0.15–0.59** (α_aff 0.29–3.96, n = 35) · **0 paire inter-composante** · **PC1 = 47.0 %** | idem | `PORTEFEUILLE:118-120` |
| **Aval M1 ; H₀′ moderne** | **R²_H(all) = 0.877643** (L2 = 0.909139) ; CV-paires **0.44–0.58**, **OOS text-level R² = 0.068** (α = 0.80), Spearman **0.21** | hold-out v2, 219 paires | `PORTEFEUILLE:121`, `:111` |
| **Aval auto-test synthétique** | **6/8 CONFIRMÉ** : L1 γ = 0.71, L2 KPZ, L4 ±0.011, L5 ratio 2.6, M1 R²_H = 0.96 | **données synthétiques** (Node) | `journal-de-bord/2026-08-29.md:97` |

---

## 5. Décisions et renversements

**Décisions structurantes.** (1) **Requalifier α = 0.67** : d'« hyperparamètre ajusté » à **exposant de classe** doté d'un mécanisme (`v0.1:12-18`). (2) **Séparer deux questions orthogonales** : « pourquoi 2/3 » (processus, KPZ) vs « comment mesurer » (métrique des signatures, Čencov) (`v0.1:105-108`). (3) **Choisir KPZ 1+1** contre marche aléatoire (1/2) et balistique (1) (`v0.1:46-52`). (4) **Hiérarchie épistémique explicite** : établi (α mesuré, R², bruit et ambiguïté documentés, Fermeture vérifiée trois fois) / hypothèse forte à falsifier (classe KPZ) / hypothèse moyenne (Fisher-Rao ≥ L2) / propositions conceptuelles (Fermeture = rigidité, mapping {2,3,5,7}, compacité ⇒ α < 1) (`v0.1:205-211`). (5) **Geler v35**, aucun nouveau corpus : « **ne jamais modifier les artefacts officiels** — tout test travaille sur des copies » (`SPEC:20`). (6) **Exclure H₀ de R2** et faire de WER = 0 le critère de sortie ; H₀ redevient un **instrument** (`SPEC_R2:15`). (7) **Ne pas revendiquer la primauté** (`AUDIT:44`).

| Décision d'origine | Renversement aval | Raison chiffrée | Source |
|---|---|---|---|
| T2 : Tracy–Widom sur les résidus de d_lex | T2 **redéfini comme test d'énergie** (T8) | « Tracy–Widom gouverne l'**énergie**, pas le déplacement » | `PORTEFEUILLE:63` |
| Prop. II : adopter Fisher-Rao/Hellinger pour d_lex | **M3 : conserver L2** | `R²_H = 0.877643` < 0.909139 − 0.02 | `:121-123` |
| « **1 PC dominant** » (§74) justifie le 1+1 | **PC1 = 47.0 %** ⇒ réduction non justifiée | PCA des déplacements | `:120` |
| Le 2/3 « émerge au-delà de quelques sauts » (P3) | **INDÉTERMINÉ** | α_local **croît** 0.11 → 0.26 | `:117` |
| H₀′ comme loi robuste | **OOS text-level R² = 0.068**, Spearman 0.21 | « REJETÉ (généralisation text-level) — corpus incomplet/hétérogène » | `:111` |
| **Critère de sortie = restitution identique (WER = 0)** | **Fidélité générative (sans copie de tokens)** ; noyau = **système formel**, atomes révisables | note insérée a posteriori | `SPEC_R2:5` |

---

## 6. Artefacts produits

Documents : les 7 fichiers de §0 (3 documents de théorie chaînés v0.1 → v0.2 → v0.3, 2 spécifications, 1 audit d'incohérences d'avril, 1 audit bibliographique).

| Artefact (sous-module `research/`) | Rôle | Contrôle |
|---|---|---|
| `nipada/falsification/nipada_v334_revalidation_v35.json` | résultat officiel §334 (R² = 0.909139, α = 0.67, VOPT, iso-nœuds) | **existe** ; lu intégralement, chiffres de §4 confirmés |
| `nipada/falsification/nipada_v334_graph_v35.json` | graphe v35 (1753 nœuds, 19 951 arêtes) | **existe** |
| `archives/scripts_v2/nipada_revalidation_v318.py` | script §318 régénérant les paires brutes | **existe**, mais **pas** à côté du JSON |
| `nipada/corpus/signed_corpus_v271_merged.json` | corpus de signatures V14 (v271) | **existe** |
| `data/corpus_scientifique.json` | 21 articles de mathématiques (technique, R2) | **existe** (liste de 21) |
| `data/author_profiles/gutenberg_texts/` | 53 textes EN/FR (fiction, R2) | **existe** (53 `.txt`) |
| `data/mass_ingestion/full_texts/` | 2 269 textes Gutenberg EN | **existe** (2 269 fichiers) |
| `data/collocation_index_literary.json`, `…_scientific.json`, `corpus_multilingue_dev.json` | index auxiliaires de R2 | **existent** |

**Aval (hors périmètre)** : `research/scripts/diagnostic_noyau/diagnostic_noyau.js` (+ README) implémentant L1–L6/M1–M2 et le schéma `pairs.json` (`d_topo, d_lex, channel, family_*, comp_*, sig_*, sim`) ; `r2_divers_results_v1.json`, `r2_technique_ar5iv_v1.json`, `r1_en_22genres_v1.json`, `r1_en_estimate_v1.json`, `nipada_holdout_v1.json`, `axeA_p1_subset_v1.json` ; registre `PORTEFEUILLE:106-134`.

---

## 7. Vocabulaire introduit / abandonné

**Forgé.** **H₀′** — la loi `d_lex ∝ d_topo^α` avec α = 0.67, distincte de « H₀ » comme nom d'hypothèse (`v0.1:11`, `v0.3:59`). **Fibration à saturation** — loi fibre/base fractionnaire et non pythagoricienne (`v0.3:67`). **Section extrémale** / **rigidité de section** (`v0.3:83`). **Obstruction de recollement (H¹ ≠ 0)** (`v0.1:135`). **Désordre quenched de transmission** (`v0.1:32`). **Bruit « 1/3-rose »** — spectre `f^{−1/3}` (`v0.2:101`). **Cadre anomal** / **super-diffusif sous-balistique** (`v0.1:73` ; `SPEC:51`). **Fonctionnelle de cohérence J = 1 − R²** ; **descente combinatoire** vs **descente géodésique continue** (`v0.3:102-112`). **Énergie du polymère** = `−log(similarité V14)` (`SPEC:176`).

**Requalifié ou abandonné.** **« Métrique de Fisher-Rao »** : promue « métrique de d_lex » (`v0.1:110`) puis **abandonnée** au profit de L2 sur §334 (`PORTEFEUILLE:123`). **« Dimension fractale ≈ 1.5 »** → **exposant dynamique** `z_KPZ = 3/2 = 1/α` (`v0.1:56`). **« Descente le long de la courbure »** → programme **ouvert**, remplacé par la descente greedy (`v0.3:112`). **« Univers infini dans un espace compact »** : conservé mais **opérationnalisé** (`v0.1:184`). **« dhātu »** : à **renommer**, l'emprunt à Pāṇini créant « une attente implicite que le système suit les règles du Dhātupātha sanskrit — ce qui n'est pas le cas » ; options **Denix**, **Kośa**, **Viveka**, **Fond/Fonds** (`ANALYSE:99-120`). **Métriques 2025** (« 100 % de fidélité sur 15 phrases », `"couverture_estimee": "59.3%"`, « ✅ Implémenté en Rust ») : **non vérifiées par défaut** — « généré par un agent, pas mesuré », « planifié, pas implémenté » ; émojis 📊🚀⚡ dans les commits = « signature des sessions autonomes 2025 » (`ANALYSE:190-201`).

---

## 9. Contradictions ou tensions repérées

**9.1** `ANALYSE` (21/04/2026) ne traite **aucun** formalisme du bloc α = 2/3 (ni KPZ, ni Čencov, ni faisceau, ni polymère, ni Tracy–Widom) : ses quatre problèmes réels concernent Panini-FS/PanLang — les regrouper crée une **fausse continuité**.
**9.2** `ANALYSE` se contredit : « **C'est faux** […] sont des **couches du même système** » (`:20-22`) puis « Ces trois définitions **ne sont pas** des niveaux d'abstraction du même système — ce sont des **produits différents** » (`:82-92`), alors que le tableau final le classe en « faux problème résolu » (`:215`).
**9.3** `ANALYSE:94` s'interrompt en pleine phrase (« **69 extractors Python** ») : la démonstration annoncée par le titre de §1 est **absente** du fichier.
**9.4** Le R² agrégé masque une strate faible : `r2_334c_intra_refs = 0.323987` sur **n = 16** (2,4 % des paires) contre 0.886587 (n = 459) et 0.901374 (n = 180).
**9.5** La « stabilité » invoquée (`v0.1:59`) est une **baisse** (0.909139 → 0.907849) ; aucun intervalle de confiance pour R² ni pour α.
**9.6** **Le test décisif est mal posé** : `v0.1:64` et `SPEC:57-71` font porter Tracy–Widom sur les résidus de d_lex, alors que TW régit la **fluctuation d'énergie libre** ; correction seulement en aval (`PORTEFEUILLE:63`) ⇒ ininterprétable tel qu'écrit.
**9.7** Deux tolérances incompatibles pour T5 (adoption à −0.005, rejet à −0.02) : la zone `[−0.02, −0.005]` n'a **aucun verdict** (`SPEC:137` ; aval à −0.005, `PORTEFEUILLE:53`).
**9.8** « **Exactement** » (`v0.1:38`) contre « **à log près** » (`v0.2:58-61`) : la v0.1 est plus forte que ce que la v0.2 autorise.
**9.9** « Théorème » de Fermeture en réalité **empirique et local** (trois familles de perturbations, un graphe à un état) — et une perturbation **a amélioré** le R² (0.898251 → 0.909139) dans la même fenêtre.
**9.10** T7 — dont `v0.3:133` fait le test « qui décide si [la cohomologie] est plus qu'un vocabulaire » — est **non mesurable** sur les données prévues : **0 paire inter-composante sur 655** (`PORTEFEUILLE:119`).
**9.11** Puissance insuffisante anticipée mais non traitée (T2 exige n ≥ 30, T1 n ≥ 10) : L1 (γ ≈ 0.18, intercept 0.074) met en cause **la forme même de H₀′**, branche qu'aucun document n'envisage ; F6 ne fixe **aucun seuil** de variation en q.
**9.12** T1/T2 ne sont **pas exécutables sur l'artefact officiel** : `SPEC:33` admet que le JSON « contient les agrégats ; les paires brutes sont régénérées par » le script §318, lequel est dans `archives/scripts_v2/` ; les chemins `nipada/…` et `data/…` ne valent que depuis `research/`.
**9.13** T4 teste un découpage **déclaré non disponible** : `SPEC:105-108` reclasse par canal (avec un piège de code signalé) alors que l'aval constate que les canaux requis **ne sont pas extraits** (`A2-P2 : non exécutable`, `PORTEFEUILLE:125`) et que L4 repose sur n = 35.
**9.14** Le critère de sortie de `SPEC_R2` (WER = 0) est remplacé par une **note marginale** (`:5`, fidélité générative sans copie de tokens) : le corps teste l'ancien critère.
**9.15** Originalité **« plausible, non certifiée »** : l'audit réserve son verdict (`journal-de-bord/2026-08-29.md:21` ; `AUDIT:35-40`) et impose « combinaison non trouvée » plutôt que « premiers ».
**9.16** Le **48/48 (0 % WER)** sert de référence (`SPEC_R2:65`) alors que la règle « vérifiable par un humain dans le code » (`ANALYSE:201`) n'est satisfaite qu'en aval (`G2 : dtp_identity_rate = 1.0`, `PORTEFEUILLE:112`).

---

## 10. Synthèse en 15 lignes

1. Périmètre = **bloc de doctrine théorique** (28–29/08/2026) sans exécution ni commit, plus un audit d'avril étranger et un audit bibliographique postérieur de 24 h.
2. **29 entrées** : 22 formalismes (F1–F22), 1 protocole (F23), 6 composants de veille (F24–F29), sans double compte.
3. Le seul corpus **pleinement établi est externe** : KPZ 1+1 (`1/2`, `1/3`, `3/2`, `α + z = 2`) et Čencov 1972 ; la contribution revendiquée est l'**application**, pas la théorie.
4. **Testables** : KPZ vs fBm (T2/T8), universalité (T4), régime court (T3), métrique (T5/T6), cohomologie (T7), anomalie (T1), dimension effective (T9).
5. **Interprétatifs** : faisceaux et H¹, fibration (et « fibration à saturation »), Fermeture, compacité ⇒ α < 1, mapping Éléments-Mères, lien Zipf, résistance effective, « descente le long de la courbure ».
6. **Absents** : catégories/colimites, connexion, holonomie, torsion, courbure (citation), Gödel (chaîne bibliographique), « graphe d'information ».
7. Prédictions clés : **γ = 2/3** (accepté si ∈ [0.55, 0.78]) · **γ_e = 1/3** · **skew ≈ +0.29** (kurtosis +0.165) · **α ± 0.02** (falsifié si > 0.05) · **R²_H ≥ 0.904** · **R²(56,H) ≈ R²(14,H)** · **ratio inter/intra > 1.5** · **PC1 ≳ 80 %** · **WER = 0**.
8. Données reprises : **α = 0.67**, **R² = 0.909139** (655 paires ; baseline 0.898251 ; seuil 0.908251 ; Δ = +0.0109), strates 0.886587/459 · 0.901374/180 · **0.323987/16**, v35 = 1753 nœuds / 19 951 arêtes, **95** composantes, VOPT 0.01/0.01/1.0/1.8, `ω_V14 = 13 082 547 408 856 533 030`.
9. **Le test décisif (T2) était mal posé** : Tracy–Widom régit l'énergie, pas le déplacement — corrigé en aval seulement.
10. **Deux renversements** : Fisher-Rao/Hellinger **rejetée** pour §334 (R²_H = 0.877643) au profit de **L2 conservée** ; dimension transverse **1+1 non justifiée** (PC1 = 47,0 %).
11. **Trois verdicts indéterminés** privent le mécanisme de preuve : L1 (γ ≈ 0.18), L2 (skew +0.387, γ_e ≈ 0.44), L3 (α_local croît 0.11 → 0.26) ; **L5 non mesurable**.
12. Règle durable d'avril : **une affirmation n'est vraie que vérifiable dans le code** ; métriques 2025 non vérifiées par défaut ; « dhātu » à renommer.
13. **L'audit conclut à des briques largement précédées** et à une **combinaison non trouvée**, avec deux travaux 2025 adjacents — sans jamais écrire « nous sommes les premiers ».
14. Le **critère de sortie a changé de nature** : de la restitution identique à la **fidélité générative sans copie de tokens**, le noyau devenant un **système formel à atomes révisables** ; H₀, KPZ, Čencov et les faisceaux sont des **instruments**.
15. Enseignement : présenter ces documents comme une **architecture d'hypothèses hiérarchisées et bornées**, sans transformer un cadre interprétatif ni un test indéterminé en résultat.
