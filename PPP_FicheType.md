# Fiche de type PPP

Patron unique pour une entrée du **cœur**. Une fiche d’objet (carte d’identité) est autre chose : elle *instancie* ces types par des assertions (spec §9.3).

Choisir **un** patron : P1 Entity–Quality–Value | P2 Relator | P3 Situation.
Les champs marqués — ne s’appliquent pas à tous les patrons.

*v2 (2026-10-08) — ajustement minimal pour la spec 2.0* :
- champs `strate`, `base_dependance`, `enonces_testables`, `remplace_par` ajoutés ;
- sortes alignées sur les patrons ; statut `déprécié` ajouté ;
- les méta-propriétés OntoClean qualifient le type de qualité.

*v2.2 (2026-10-10)* : `dimension_comparee` fixée par un contraste spécialisé, libre pour le général (spec §9.7 B) ; `ce_qui_est_saillant` réservé hors du premier cycle (spec §9.9) ; `facettes` = familles de lecture (spec §9.7 L, X9) ; plus de mode d’assemblage (spec §9.7 A). Aucun nouveau champ.

*2026-10-19 (série 72 bis, décision de l’éditeur du projet ; spec §9.7 P, point 7)* : rappel, dans le patron, de la règle permanente : état de l’art et échelles de mesure existantes, avec sources et statut de lecture. Pour un type, la rubrique `mesure` (gabarit : `docs/proposition-rubrique-mesure.md`) et `references` y satisfont.

*2026-11-15 (série 112, demande acceptée, choix de relecture (2026-11-15) ; amendement de la ceinture, §0.2 : échelles et régions, bases de dépendance ; le noyau ne change pas)* : deux champs optionnels. (1) `espace_valeurs.choix_multiples: oui` : sur une échelle nominale, les régions peuvent se combiner sur un même porteur ; absent ou `non`, un seul choix. Justification : `ppp:odourCharacter` notait déjà en mots qu’une odeur mêlée se dit par plusieurs assertions, une par caractère net ; le champ le dit en clair à la machine, sans changer le patron P1 (une région par assertion). (2) `condition_NA_region_base: <clé>` : la clé de la région de la base qui rend le type sans objet, la base étant déjà citée dans `base_dependance.types`. Justification : `condition_NA` disait cette région seulement dans une phrase (« intensité `noOdour` ») ; le champ la rend lisible et vérifiable. Le champ est écrit à côté de `condition_NA`, et non dessous (`condition_NA.region_base`), parce que `condition_NA` est une phrase affichée et traduite : en faire une liste de clés changerait son affichage et sa traduction (choix par défaut de la série 112, à confirmer). Renseignés : `ppp:odourCharacter` (les deux), `ppp:perceivedPitch` (`noPitch` de `ppp:pitchClarity`). `fiches/compte.py` ne contrôle pas le format des champs du patron : rien n’y est ajouté.

*2026-11-15 (série 114, choix de relecture (2026-11-15) ; amendement de la ceinture, §0.2 ; le noyau ne change pas)* : bloc `episodes_a_realiser`. (1) Champ facultatif `dimension_comparee`, pour un épisode du contraste général (`ppp:perceptualContrast`) : la qualité comparée, que l’assertion écrite à la réalisation déclarera comme `ppp:comparedDimension` (axiome 3 de la fiche). Justification : avant cet amendement, la qualité comparée ne pouvait s’écrire que dans la consigne et la note, où rien ne la vérifie. (2) Les épisodes de la vue sont permis : ils préparent un exemplaire ou un second régime (E5), mais ne changent pas le palier, car X17 ne vise que le toucher, l’odorat et l’ouïe à défaut d’enregistrement ; pour la vue, la voie reste un exemplaire dans `fiches/exemplaires.yaml`. Précision du 2026-12-02 (choix de relecture (2026-12-02)) : seuls les épisodes dont la modalité propre est le toucher, l’odorat ou l’ouïe (à défaut d’enregistrement) tiennent lieu d’exemplaire ; un épisode à l’écran ou à la vue ne compte jamais pour le palier. Pour un type qui se perçoit aussi par la vue, ces substituts peuvent compléter les régions couvertes, mais seulement à côté d’au moins un exemplaire relu, réellement observé ; des substituts seuls ne publient jamais un type visible, parce qu’une photo sous licence peut y servir d’exemplaire. Les repères du goût ne changent pas.

*2026-11-26 (choix de relecture (2026-11-26) ; amendement de la ceinture ; le noyau ne change pas)* : bloc `episodes_a_realiser`, champ `dimension_comparee` étendu à l’écart perçu au modèle (`ppp:deviationFromModel`) : un type P1, comme pour le contraste général. Justification : les épisodes de cette fiche déclarent eux aussi la qualité comparée de leur assertion. Corrigé le même jour : la liste de types de forme qui devait porter le tracé est retirée ; aucun type ne dit le tracé d’une figure, distinct de la netteté du bord, et les comparaisons de tracé restent hors fiche en attendant (question ouverte).

*2026-11-27 (choix de relecture (2026-11-27))* : bloc `episodes_a_realiser`, champ `rang_exemplaire` : la valeur `variante`, déjà employée par plusieurs fiches (formes planes, formes de volume, écart perçu au modèle), est ajoutée à la liste (`principal | second | variante`) et définie : un épisode de plus, qui ne tient lieu ni du principal ni du second ; c’est en général un épisode lié à un autre, un épisode de tolérance ou un épisode douteux, mais le doute seul n’impose pas ce rang ; `second` reste le deuxième épisode d’une même région.

*2026-11-21 (série 120, choix de relecture (2026-11-21) ; amendement de la ceinture, §0.2 ; le noyau ne change pas ; spec §9.7 Q)* : bloc `ancrage`, rempli dans toutes les fiches actives et dans la réserve. Il dit selon quelle dimension la valeur du type se distribue ou se réalise dans le porteur tel qu’il est perçu : `dimension` (liste fermée : espace | temps | espace et temps), `note_ancrage` (une phrase qui justifie le choix), leurs pendants anglais `dimension_en` et `note_ancrage_en`, l’empreinte du français, et `doute: oui` avec un motif quand le classement est discutable. C’est un test de cohérence, pour qu’aucune fiche ne suppose sans le dire un modèle visuel ; il ne change ni les paliers ni la publiabilité. L’anglais est écrit dans la fiche, pas dans le gabarit `fiches/en/`, parce que le contrôle du site refuse dans un gabarit une clé que la maquette ne déclare pas traduisible.

*v2.8 (2026-10-12, série 34, décisions de l’éditeur du projet)* : champ optionnel `labels_alternatifs_en` (T38 : labels alternatifs anglais, affichés et cherchables sur le site anglais ; pendant de `labels_alternatifs`, en français) ; `conditions_critiques` : `distance` et `angle` déclarables par un type à deux sens quand ils sont critiques à la vue (spec §9.7 H, règle 3, exception ; règle 4 : « sans objet » n’est pas « inconnu »).

*v2.6 (2026-10-11, série 7)* : champ optionnel `labels_regions_propres` d’un contraste spécialisé (spec §9.7 B, T34) ; renvoi de `etat_de_l_art` au format `docs/bibliographie-par-type.md#groupe-…` et appel des références par `[[id]]` (spec §9.7 P) ; usage des images (`usage`, `lien_externe`, spec X16, Q15).

*v2.5 (2026-10-10, série 6)* : « condition de perception » nom canonique, « condition d’observation » en alternatif (spec §9.7 H, C1) ; crédit des images des objets d’exemplaires (`credit`, spec X16, Q15), patron ci-dessous ; « régime de perception » pour une combinaison de facettes.

*v2.4 (2026-10-10, exigence de l’éditeur du projet sur les sources ; spec §9.7 P, X15)* : champs `references_statut`, `references` et `etat_de_l_art` ; dans `alignements_externes`, `reference_id` renvoie à une entrée de `references`. Tout emprunt à un travail existant (classification, ontologie, théorie, étude) est cité ; une source non vérifiée est marquée comme telle, jamais présentée comme vérifiée. Règles de validation : chaque entrée a un statut ; une entrée autre que « non vérifiée » a un DOI ou une URL de vérification ; une fiche promue au cœur a au moins une référence autre que « non vérifiée », ou `references_statut` « aucune source trouvée », daté. L’exemple de la densité reçoit ses références.

*v2.3 (2026-10-10, crash tests ; position de travail, révisable par l’éditeur du projet)* : champ optionnel `conditions_critiques` (facettes de la condition de perception dont la région dépend fortement, spec §9.7 H, A5) ; pour `tendsToProduce`, champs `depuis` (région source) et `sous_conditions` (spec §9.2, 7), relation ouverte à tout type P1 ou P2. Le bloc de l’exemple redevient du YAML valide (X5) : `définition` et `contre_exemple` en scalaires repliés (`>-`), texte inchangé. Contenu de l’exemple inchangé (`fiches/perceptualDensity.yaml` fait foi ; `conditions_critiques` y sera décidé en partie 2).

*v2.2.3 (2026-10-10)* : champ optionnel `alignements_externes` (spec §9.7 O) ; exemple de la densité : `separableFrom` `ppp:saturation` (l’intensité passe en `attente`, spec §9.9).

*v2.2.2 (2026-10-10)* : labels FR des régions de la densité « clairsemé / dense / très dense » (décision de l’éditeur du projet, T17) ; exemple réaligné sur la seconde relecture explicative.

*2026-10-10, après la relecture explicative* : exemple de la densité réaligné sur `fiches/perceptualDensity.yaml`, qui fait foi. Aucun champ du patron modifié.

*v2.1.8 (2026-10-08)* : OntoClean en lecture conceptuelle (champ `unite` ajouté) ; `axiomes` à double libellé, conceptuel puis règle de validation (spec §9.8, A5).

*v2.1 (2026-10-08) — tests de design (spec §9.7)* :
- `regions` structurées (clé, rang, sens croissant, repère, exemplaires) ;
- `exemplaires` (ids d’assertions), `statut_epistemique`, `introduit_en` / `modifie_en`, `label_court`, `grandeur_physique_homonyme`, `mode_de_presentation`, `facettes`, `dimension_comparee` (P2 paramétré) ;
- `remplace_par` multivalué ; `voisins_a_ne_pas_confondre` devient la relation `confusableWith` ;
- le bloc `application` sort du fichier (X7) ;
- exemple *densité* refait.

Le bloc doit être du YAML valide (spec §12, X5). Ids : convention X1 (`ppp:` + lowerCamelCase anglais sur le label complet). Tout id cité doit être défini, par une fiche ou par le registre de la spec, Annexe A (A12).

---

## Patron vide

```
id:                 "ppp:"
label_fr:
label_en:
label_court:        # le mot qu’on dit à voix haute, même sens (« densité »)
labels_alternatifs: # jargon d’atelier, marqué comme tel
labels_alternatifs_en: # optionnel (v2.8, T38) : labels alternatifs anglais (anciens labels anglais, termes du métier en anglais)
patron:             P1 | P2 | P3
sorte:              qualité (P1) | relateur (P2) | régime d’épisode (P3)
sous_sorte:         gestalt (qualité d’une configuration, P1 seulement) | —
strate:             formel | semi-formel | —   # deux strates seulement ; — pour P3, l’attentionnel n’est pas une strate (spec §0.3, A9)
base_dependance:    # semi-formel : seule source de dependsOn, vers chaque type listé (formel ou semi-formel) ; ≥ 1 formel, directement ou transitivement
  types:            []
  facteurs_non_perceptuels: []   # [{facteur, lien_perceptible: id d’un type perceptuel de la base}] ; sortes libres (Q2)
facettes:           []   # optionnel, multivalué : familles de lecture des dérivés (clés du registre des familles, spec §9.7 L, X9) ; un type peut être dans plusieurs

définition:         (une phrase, sans jugement ; passe le test de neutralité, spec §0.4)
question_attentionnelle:
contre_exemple:
grandeur_physique_homonyme:   # grandeur mesurée portant le même nom, à ne pas confondre (spec §9.7, J)
mesure:             # gabarit : docs/proposition-rubrique-mesure.md (spec §9.7 P, point 7)
modalites:          # sens par lesquels le type est décrit et éprouvé : vision | toucher | audition | odorat (série 43) | bouche (série 72) ; chaque assertion en déclare une, l’épisode l’ensemble (spec §9.3, §9.7 H) ; ≠ conditions de perception ; identité intermodale : Q13
mode_de_presentation:  image | séquence | échantillon | protocole   # minimum pour montrer les régions
conditions_critiques: []   # optionnel (v2.3) : facettes du régime de perception dont la région dépend fortement, parmi presentation | lumiere | distance | angle | duree | geste | temperature_objet | production | bruit_de_fond | exposition | air | nez | temperature_bouchee | avant | moment (`production` et `bruit_de_fond` pour un type de l’ouïe seule, `exposition` et `air` pour un type de l’odorat seul : spec §9.7 H, règles 9 et 10, série 43, à relire ; `geste` et `temperature_objet` pour un type au toucher seul : spec §9.7 H, règles 3 et 8 ; `distance` et `angle` restent déclarables par un type à deux sens s’ils sont critiques à la vue : règle 3, exception, série 34) ; une facette critique `unknown` dans l’épisode impose « non tranché » (spec §9.7 H, A5)
conditions_fixees: {}     # optionnel (série 78 ter, choix de relecture (2026-10-20)) : valeurs de facette que la définition du type impose, ex. `conditions_fixees: {moment: firstBite}` ; une assertion dont l’épisode déclare une autre valeur est invalide pour ce type, et le contrôle du site la refuse, l’observation restant en note d’épisode ; `unknown` est accepté, noté « non tranché » et exclu de E1. Une facette de `conditions_fixees` est d’office comparée à valeur égale dans E1 ; la mettre aussi dans `conditions_critiques` ne change rien (spec §9.7 H, règle 12)

ancrage:            # (2026-11-21, spec §9.7 Q) selon quelle dimension la valeur se distribue ou se réalise dans le porteur tel qu’il est perçu ; test de cohérence, sans thèse sur la nature de l’espace et du temps
  dimension:        espace | temps | espace et temps   # temps : la valeur n’existe qu’à travers un déroulement (rythme, montée et persistance en bouche, évolution d’une odeur) ; espace : elle se lit dans une configuration étendue, même saisie d’un coup d’œil ; espace et temps : les deux sont constitutifs, et non simplement présents. Qu’une observation prenne du temps ne suffit pas
  dimension_en:     space | time | space and time
  note_ancrage:     # une phrase, en français, qui justifie le choix
  note_ancrage_en:  # la même phrase, écrite en anglais
  empreinte:        # langues.empreinte(note_ancrage), entre guillemets
  doute:            # oui quand le classement est discutable, avec motif_doute et motif_doute_en ; absent sinon
porteur:            # P1 : exactement 1. P2 : arité ≥ 2, rôles nommés. P3 : l’épisode.
arité:              # P2
dimension_comparee: # P2 contraste : un spécialisé (ex. ppp:lightnessContrast) fixe ici l’id d’un type P1 ; le général (ppp:perceptualContrast) la laisse vide, chaque assertion déclare alors ppp:comparedDimension (spec §9.7 B)
# ce_qui_est_saillant : réservé hors du premier cycle (spec §9.9), ne pas remplir
condition_NA:       # quand la carte d’identité coche « non applicable » (sans décision de calendrier)
condition_NA_region_base:  # optionnel (2026-11-15) : la clé de la région de la base qui rend le type sans objet (ex. `noOdour` de ppp:odourIntensity pour ppp:odourCharacter) ; le type qui la porte est cité dans base_dependance.types ; absent : aucune région de la base ne le rend sans objet

espace_valeurs:
  echelle:          nominale | ordinale | intervalle | ratio   # nominale : régions = catégories
  sens_croissant:   # ordinale : du rang 1 vers le rang n, ce qui augmente
  voisinages:       # nominale : voisinages déclarés, sinon aucune adjacence
  choix_multiples:  # optionnel (2026-11-15), nominale seulement : oui quand les régions ne sont pas ordonnées et peuvent se combiner sur un même porteur (une odeur qui rappelle à la fois le cuir et la fumée), chaque région dans sa propre assertion ; absent ou non : un seul choix
  numerique:        non | oui (unité / jauge)
  regions:
    - cle:          # anglais, lowerCamelCase, passe le test de neutralité, jamais réemployée
      label_fr:
      label_en:
      rang:         # ordinale seulement (1 = pôle bas)
      repere:       # une phrase pour se repérer
      exemplaires:  []   # ids d’assertions (≥ 1 par région, ≥ 2 régimes au total)
labels_regions_propres:   # optionnel (v2.6, spec §9.7 B, T34) : P2 spécialisé dont la dimension comparée n’a pas de bout d’échelle ; affichage seulement, les régions restent celles du général
  - cle:            # clé d’une région du général (même clé, même rang)
    label_fr:       # label propre affiché sur la fiche du spécialisé (passe A2 et A10)
    label_en:
    region_generale:  # id de la région du général, ex. ppp:perceptualContrast/weak ; le site peut l’afficher à côté

identite:           # en quoi ce n’est PAS le voisin le plus proche

relations:          # dependsOn n’y figure pas (voir base_dependance) ; symétriques écrites une seule fois
  - type:           integralWith | separableFrom | confusableWith | tendsToProduce
    cible:          "ppp:"   # jamais un id en attente (A12)
    depuis:         # tendsToProduce seulement : clé de la région source de ce type
    sous_conditions: []   # tendsToProduce seulement : facettes et valeurs du régime (ex. lumiere: raking) ; un énoncé testable de structure l’accompagne
    note:
alignements_externes:  # optionnel (spec §9.7 O) : dimension d'une classification publiée rapprochée de ce type
  - relation:       skos:closeMatch | skos:relatedMatch   # jamais skos:exactMatch pour une mesure calculée
    cible:          (nom de la dimension dans la source)
    reference:      (référence vérifiée, DOI ou URL)
    reference_id:   (id d'une entrée de references ci-dessous ; la référence complète et son statut y figurent)
    note:           (nature de la source — mesure, système, catégorie ; ce qu'on en reprend)

# Rappel (spec §9.7 P, point 7 ; décision de l’éditeur du projet, 2026-10-19) : état de l'art et échelles de mesure existantes,
# avec sources et statut de lecture. Pour un type : references, etat_de_l_art et la rubrique mesure
# (champ mesure ci-dessus ; gabarit : docs/proposition-rubrique-mesure.md). Aucune échelle trouvée : l'écrire, avec la date.
references_statut:  renseignées | à renseigner | aucune source trouvée (recherche faite le AAAA-MM-JJ, bases consultées)   # spec §9.7 P
references:         # tout travail existant sur lequel la fiche s'appuie (classification, ontologie, théorie, étude) ; [] si aucune
  - id:             (clé courte, ex. tamura1978)
    citation:       (auteurs, année, titre, support, pages)
    doi_ou_url:     (DOI sous forme https://doi.org/…, ou URL de la notice ou de la page vérifiée ; `null` si aucune page n'a été consultée (l'ISBN va alors à la fin de `citation`))
    role:           fonde | alimente | discute | contraste
    statut_verification: vérifiée sur la source | vérifiée sur résumé ou source secondaire | non vérifiée
    verifie_le:     (AAAA-MM-JJ)
    verifie_sur:    (ce qui a été vu — texte, résumé, métadonnées Crossref, notice de bibliothèque, page de l'éditeur)
    reprend:        (ce que PPP en reprend, en langage courant)
    ne_reprend_pas: (ce que PPP n'en reprend pas)
    note_verification:  # optionnel — affirmation de la fiche que la source vue ne permet pas de confirmer
# Appel dans le texte (v2.6, spec §9.7 P, point 4 bis) : dans etat_de_l_art et les note…, écrire [[id]] juste après la mention en clair
# (« Durgin (1995) [[durgin1995]] ») ; l'id doit exister dans references de la fiche.
# Avec la rubrique mesure, etat_de_l_art couvre l'état de l'art et les échelles de mesure existantes (spec §9.7 P, point 7).
etat_de_l_art:      (2 à 5 phrases en langage courant ; références appelées par [[id]] ; finit par le lien docs/bibliographie-par-type.md#groupe-<groupe>)
etat_de_l_art_renvoi: docs/bibliographie-par-type.md#groupe-   # v2.6 : ancre stable du groupe (groupe-texture, groupe-couleur, groupe-forme, groupe-organisation, groupe-matiere, groupe-joint, groupe-etagement, groupe-contrastes)

ontoClean:          # LECTURE CONCEPTUELLE : méta-propriétés du type, dont les instances sont des
                    # qualités (ou relateurs) particulières ; pas de la propriété de l’objet « avoir telle région ».
                    # Dans le modèle machine, ces instances n’existent pas (spec §9.8).
  rigidite:         +R | ~R | -R
  identite_propre:  +I | -I
  unite:            +U | ~U | -U | —   # — : non encore évaluée
  dependance:       +D | -D

axiomes:            # ce qui est toujours vrai du type, avec double libellé (spec §9.8)
  - conceptuel:     # énoncé en langue contrainte, éventuellement sur des instances
    validation:     # traduction en règle sur les assertions (ppp:about, ppp:inRegion, ppp:role…)

nanay:              y prêter attention fait une différence ? (oui, et comment ; formulation neutre)
transfert:          objet conçu | tableau | cuisine/high-tech | échec → application

enonces_testables:  # spec §0.2 : au moins un pour un type du cœur
  - id:             E1 | E2 | E3 | E4 | E5 | E6
    nature:         existence (E1, E4, E5, E6) | structure (E2, E3 ; défaut pour un énoncé propre)   # spec §9.7 F
    enonce:
    statut_epistemique: non éprouvé | corroboré | contesté | réfuté
    epreuve:        # référence publique : versions de la fiche, de la page publiée et du matériel montré

cq_couvertes:       # numéros
statut:             candidat | cœur | application | attente | rejeté | déprécié   # promotion / rétrogradation : spec §9.7 M
statut_epistemique: non éprouvé | corroboré | contesté | réfuté   # dérivé (spec §9.7, F)
introduit_en:       # version
modifie_en:         # [{version, motif, decision}]
remplace_par:       # si déprécié : [{cible: id de type ou de région, motif, decision}]
```

Opérations (`op:`), partitions C-K et lexique d’atelier ne figurent **pas** dans ce fichier. Ils vivent dans des fichiers `app:` / `op:` qui référencent l’id (spec §9.7, K).

## Champs de travail (hors patron, non publiés comme contenu)

Noms de clés fixés en v2.8 (renommés en série 9 ; anciens noms : `valide_par_la_relecture`, `a_valider_par_la_relecture`) :

```
relecture_explicative:        # ce que la relecture explicative a relu
  date: AAAA-MM-JJ
  champs: []                  # champs relus et corrigés en langage courant
  a_reconfirmer: []           # {champ, avant, apres, raison} : phrase relue puis corrigée, à re-confirmer
a_relire: []                  # noms de champs seulement, préremplis par l'équipe, à relire en relecture explicative
remarque: []                  # facultatif : résumés libres des modifications (série 14) ; jamais compté comme un champ
manques: []
bloque_par: []
```

Une nouvelle fiche porte en `a_relire` tous ses champs en langage courant et ses références (`fiches/compte.py` la compte « en attente de la relecture explicative »).

### Substituts d’exemplaires (spec X17, série 90)

Deux champs facultatifs, ajoutés par choix de relecture (2026-11-02), pour appliquer les décisions de l’éditeur du projet (*à relire*). Ils comptent pour les paliers de publication seulement si la fiche est relue (rien en `a_relire`) ; leurs textes se relisent avec elle (`a_relire: [episodes_a_realiser]`, `[espace_valeurs]`). Un épisode ajouté à une fiche publiée se relit avec la série qui l’ajoute : `a_relire` reste vide, et une ligne de `relecture_explicative` le dit (choix de relecture (2026-11-11)).

```
episodes_a_realiser:          # toucher, odorat, ouïe à défaut d'enregistrement : tiennent lieu d'exemplaire ; vue : permis, sans effet sur les paliers ; pour un type aussi visible, seulement à côté d'un exemplaire relu réellement observé (choix de relecture (2026-12-02))
  - id:             # ppp-a:… (id réservé à l’assertion qui sera écrite dans fiches/exemplaires.yaml à la réalisation)
    realisation:    a_realiser      # seule valeur admise ; ni observateur, ni date d'observation, ni résultat
    region_attendue:  # clé d’une région de la fiche : une prédiction, pas une assertion (`region` accepté, forme antérieure)
    rang_exemplaire:  # facultatif : principal | second | variante ; principal : l’épisode qui illustre d’abord la région ; second : le deuxième épisode de la même région ; variante : un épisode de plus, qui ne tient lieu ni du principal ni du second ; c’est en général un épisode lié à un autre, un épisode de tolérance ou un épisode douteux, mais le doute seul n’impose pas ce rang (choix de relecture (2026-11-27))
    lie_a:          # facultatif : id d’un autre épisode portant sur le même objet seulement (deux vues, deux distances), ou sur la même paire pour l’écart perçu au modèle, chacun avec sa propre assertion ; une paire d’objets distincts hors ce cas, ou un épisode qui lève un doute sur un autre objet, se décrit dans la note, sans lie_a (choix de relecture (2026-11-30) ; remplace la règle du 2026-11-02, qui l’admettait aussi pour « un épisode qui lève un doute »)
    dimension_comparee: # facultatif (2026-11-15), contraste général et écart au modèle (2026-11-26) : la qualité comparée (`ppp:…`, un type P1), déclarée par l’assertion comme ppp:comparedDimension
    objet:          # description : matériaux, dimensions, état, provenance déclarée ; aucun nom de marchand
    objet_en:
    preparation:    # ce qu’il faut faire avant : se procurer, mesurer, peser (la masse réelle prime), déclarer (fraîcheur, plis, colle)
    preparation_en:
    consigne:       # ce qu’on dit à l’observateur, mot pour mot (la question attentionnelle, ou le geste et la question)
    consigne_en:
    conditions:     # facettes : presentation, geste, temperature_objet, duree, yeux (ouverts | fermés), yeux_en ; note, note_en : posture, sécurité, étalonnage
    doute:          oui | non       # oui : compte pour le palier 2, pas pour X17 (f) (choix de relecture (2026-11-02))
    motif_doute:    # si doute: oui
    motif_doute_en:
    note:           # facultatif : repère de la fiche repris, raison du choix
    note_en:
    texte_fr:       # la prédiction, en une ou deux phrases
    texte_en:
espace_valeurs:
  regions:
    - cle:
      repere:       # la phrase reprend la substance et la concentration
      preparation:  # Goût seulement ; absente : le repère reste « à caler » et ne compte pas (choix de relecture (2026-11-02))
        substance:      # ex. caféine
        substance_en:
        concentration:  # ex. 0,195 g/l ; jamais une valeur qui ne figure pas dans la source
        concentration_en: # même valeur, point décimal (0.195 g/l)
        solvant:        # ex. eau neutre (ISO 3972, 5.1)
        solvant_en:
        temperature:    # ex. vers 20 °C, comme l’eau de rinçage
        temperature_en:
        origine:        # où la source donne la valeur (tableau, point)
        origine_en:
        source: []      # ids de references de la fiche ; aucune « non vérifiée »
        doute:          oui | non   # oui : le cran choisi pour cette concentration est discutable ; compte pour le palier 2, pas pour X17 (f) (choix de relecture (2026-11-02))
        motif_doute:    # si doute: oui
        motif_doute_en:
        note:           # facultatif : ce qui reste à déclarer, même si doute: non
        note_en:
```

Champs traduisibles (pendants `_en`, affichés sur la page anglaise ; série 91, choix de relecture (2026-11-02)) : épisodes : `objet`, `preparation`, `consigne`, `conditions.yeux`, `conditions.note`, `motif_doute`, `note`, `texte_fr` (`texte_en`) ; préparation d’une région : `substance`, `concentration`, `solvant`, `temperature`, `origine`, `motif_doute`, `note`. Un champ `_en` absent : la page anglaise montre le français.

Un épisode à réaliser n’est ni une épreuve faite ni un accord entre observateurs. Il porte ce qu’il faut pour qu’un tiers le réalise tel quel : objet, préparation, consigne, conditions, région attendue (choix de relecture (2026-11-02)). Une solution de référence cale l’échelle ; elle n’est pas un exemplaire d’aliment.

---

## Exemple rempli — Densité perceptive (P1)

*Réaligné le 2026-10-10 sur `fiches/perceptualDensity.yaml`, qui fait foi (définition, question et contre-exemple relus en relecture explicative). Les champs de travail de la fiche (`relecture_explicative`, `manques`…) ne sont pas repris ici. Labels de région « clairsemé / dense / très dense » : décision de l’éditeur du projet, spec 2.2.2 (`fiches/QUESTIONS-A-TRANCHER.md`, T17).*

```
id:                 ppp:perceptualDensity
label_fr:           densité perceptive
label_en:           perceptual density
label_court:        densité
labels_alternatifs: []
patron:             P1
sorte:              qualité
sous_sorte:         —
strate:             semi-formel
base_dependance:
  types:            [ppp:contour, ppp:distribution]   # contour formel ; distribution P1 gestalt semi-formelle, de base ppp:contour
  facteurs_non_perceptuels: []
facettes:           [organisation]

définition: >-
                    Quantité d’éléments ou de détails distincts qu’on perçoit dans un objet ou une zone,
                    rapportée à sa taille : d’aucun élément distinct à des éléments qui couvrent presque tout le fond.
question_attentionnelle: Pour sa taille, l’objet ou la zone contient-il peu ou beaucoup d’éléments distincts ?
contre_exemple: >-
                    Une seule tache rouge très saturée sur un mur blanc attire le regard, mais elle ne fait qu’un
                    élément : le mur compte très peu d’éléments pour sa taille, et ce qui frappe tient à la saturation
                    et au contraste. Un enduit finement granuleux ne montre pas d’éléments distincts : sa texture est
                    fine, mais il ne compte pas pour autant beaucoup d’éléments.
grandeur_physique_homonyme: masse volumique (densité au sens physique), aucune région ne s’en déduit.
modalites:          [vision]   # ajouter `toucher` à `modalites` quand la fiche est décrite et éprouvée au toucher ; second type seulement si l’accord ne passe pas d’un sens à l’autre (Q13)
mode_de_presentation: image

ancrage:
  dimension:        espace
  dimension_en:     space
  note_ancrage:     'la quantité d’éléments distincts se rapporte à la taille de l’objet ou de la zone : une configuration étendue'
  note_ancrage_en:  'the quantity of distinct elements is related to the size of the object or area: an extended configuration'
  empreinte:        '105c3014'
porteur:            un objet d’attention, ou une partie / une zone
arité:              1
condition_NA:       porteur sans étendue perceptible (point, instant isolé).
                    Une surface uniforme est APPLICABLE, en région `uniform`.

espace_valeurs:
  echelle:          ordinale
  sens_croissant:   de `uniform` (rang 1) vers `veryDense` (rang 5), le nombre d’éléments distincts perçus augmente
  numerique:        non   # un rang de nuancier est un attribut d’application, pas une région
  regions:
    - cle: uniform
      label_fr: uniforme
      label_en: uniform
      rang: 1
      repere: aucun élément distinct, variation imperceptible (un mur enduit, un aplat)
      exemplaires: []
    - cle: sparse
      label_fr: clairsemé   # ex-« aéré » (2.2.2, T17)
      label_en: sparse
      rang: 2
      repere: quelques éléments isolés sur un fond qui domine (une page de titre)
      exemplaires: [ppp-a:pilote-0203]   # fiches/exemplaires.yaml
    - cle: moderate
      label_fr: moyen
      label_en: moderate
      rang: 3
      repere: éléments et fond à parts comparables (une page de texte courant)
      exemplaires: []
    - cle: dense
      label_fr: dense       # ex-« chargé » (2.2.2, T17)
      label_en: dense
      rang: 4
      repere: les éléments dominent le fond (un parement de briques à motifs)
      exemplaires: [ppp-a:pilote-0202]   # fiches/exemplaires.yaml
    - cle: veryDense
      label_fr: très dense  # ex-« très chargé » (2.2.2, T17)
      label_en: very dense
      rang: 5
      repere: le fond n’est presque plus perceptible (une mosaïque serrée)
      exemplaires: []

identite:           Quantité d’éléments perçus, pas force d’une couleur (saturation), pas taille des reliefs d’une surface (texture).

relations:
  - type: separableFrom
    cible: ppp:saturation
    note: une zone peut être très saturée et clairsemée (une seule tache saturée sur fond uniforme)
  - type: confusableWith
    cible: ppp:texture
    note: une texture fine peut faire paraître une surface dense ; la texture, c’est la taille des reliefs d’une surface,
          la densité compte des éléments distincts
  - type: confusableWith
    cible: ppp:negativeSpace
    note: l’espace négatif dit si les espaces entre les éléments se lisent comme des formes ;
          une zone peu dense peut en avoir peu ou beaucoup

references_statut:  renseignées
references:
  - id:             durgin1995
    citation:       "Durgin, F. H. (1995). Texture density adaptation and the perceived numerosity and distribution of texture. Journal of Experimental Psychology: Human Perception and Performance, 21(1), 149–169."
    doi_ou_url:     https://doi.org/10.1037/0096-1523.21.1.149
    role:           alimente
    statut_verification: vérifiée sur résumé ou source secondaire
    verifie_le:     "2026-10-10"
    verifie_sur:    métadonnées Crossref et résumé (OpenAlex)
    reprend:        la densité perçue comme dimension distincte du nombre d'éléments et de leur répartition
    ne_reprend_pas: les mesures d'adaptation et les champs de points
etat_de_l_art:      >-
  Durgin (1995) [[durgin1995]] étudie la densité de texture perçue, distinguée de la numérosité et de la répartition des éléments,
  et montre qu'elle s'adapte. La densité au sens physique (masse volumique) est un homonyme. Aucune source trouvée
  ne fixe des régions perçues de densité. Détail : docs/bibliographie-par-type.md#groupe-organisation.
etat_de_l_art_renvoi: docs/bibliographie-par-type.md#groupe-organisation

ontoClean:          # lecture conceptuelle, sur le type ppp:perceptualDensity (instances : densités particulières)
  rigidite:         +R   # toute densité particulière est nécessairement une densité
  identite_propre:  +I   # même porteur + même type (au même instant) ⇒ même densité particulière
                         # machine : même ppp:about + même type + même épisode ⇒ une seule région (CQ20)
  unite:            —    # non encore évaluée (pilote)
  dependance:       +D   # une densité particulière dépend existentiellement de son porteur
                         # machine : toute assertion de ce type a un ppp:about
  # « Être très dense » est une propriété de l’OBJET (il peut changer de région) :
  # ce n’est pas un type PPP mais une région (ppp:perceptualDensity/veryDense) attribuée par une assertion.

axiomes:
  - conceptuel:     Toute qualité particulière de ce type inhère à exactement un porteur.
    validation:     Toute assertion de type ppp:perceptualDensity a exactement un ppp:about.
  - conceptuel:     Les 5 régions sont deux à deux disjointes et totalement ordonnées par rang.
    validation:     Les 5 ppp:Region de l’échelle du type ont des ppp:rank distincts, de 1 à 5 ; une assertion a au plus un ppp:inRegion.
  - conceptuel:     Une région de cet espace n’est pas un sous-type du type.
    validation:     Aucune ppp:Region n’est sujet ou objet de ppp:specializes.

nanay:              Oui — passer de « je regarde la forme » à « je vois combien c’est dense ou clairsemé »
                    modifie la description de l’expérience (place du fond, parcours du regard).
transfert:          objet conçu oui | tableau oui (composition) | cuisine oui (décor vs lisse) |
                    high-tech oui (face clairsemée vs face très dense en informations)

enonces_testables:
  - id: E1
    nature: existence
    enonce: sur 6 à 10 objets publics, accord inter-observateurs à une région près, au-dessus du seuil fixé avant l’épreuve
    statut_epistemique: non éprouvé
    epreuve: null
  - id: E2
    nature: structure
    enonce: on peut faire varier la densité en tenant la saturation constante (une tache saturée sur fond uniforme vs un semis serré de taches de même saturation)
    statut_epistemique: non éprouvé
    epreuve: null
  - id: E4
    nature: existence
    enonce: l’accord ne baisse pas entre observateurs qui aiment et n’aiment pas les objets très denses
    statut_epistemique: non éprouvé
    epreuve: null

cq_couvertes:       CQ1, CQ2, CQ4a–e, CQ12a–e, CQ14, CQ16a, CQ23, CQ24
statut:             candidat
statut_epistemique: non éprouvé
introduit_en:       "2.1"
modifie_en:         ["2.2.2", "2.2.3"]
remplace_par:       []
```

### Ce que la fiche change par rapport à v0.2

v0.2 disait : *« Quantité d’information perceptive par unité de surface ou de temps »* + exemples + relations `Distribution, Niveaux d’échelle, Vide actif`.

Ici on a en plus :
- **ce n’est pas la saturation** (l’intensité, en `attente` depuis la v2.2.3, n’est plus citée) ;
- **échelle ordinale à cinq régions**, avec clé, rang, sens croissant et repère, dont un pôle bas `uniform` montrable ;
- **N/A** réservé à l’absence d’étendue ;
- **séparable de la saturation** ;
- **l’espace négatif n’est pas la région « clairsemé »** ;
- **le type de qualité est rigide (+R)**, l’objet changeant seulement de région ;
- **une base qui passe A9** ;
- **aucune corrélation affichée comme intégralité** (le lien avec les niveaux d’échelle est retiré jusqu’à une épreuve).

C’est ça, la liste rendue utile.

---

## Objet d’exemplaire et crédit de l’image (`fiches/exemplaires.yaml` ; v2.5, spec X16, Q15)

Les exemplaires d’une fiche sont des ids d’assertions ; l’objet et son image sont décrits une fois dans `fiches/exemplaires.yaml`. Une assertion que son auteur juge discutable porte `doute: oui` (v2.6, spec §9.7 G, T35 ; champ éditorial, hors ontologie) ; la raison va dans `note`, qui ne commence plus par « contestable » (tout exemplaire est contestable au sens du §13). Chaque objet ou image porte un `credit`, relevé sur la page de l’image (API Wikimedia Commons, API du musée…) ; une valeur inconnue s’écrit « à renseigner ». **Règle d’usage (v2.6, décision de l’éditeur du projet, Q15 ; spec X16)** : une image réellement libre (Commons sous licence CC, domaine public avéré, Met Open Access) est reproduite avec son crédit complet (`usage: image_reproduite`) ; toute autre image (domaine public « selon le pays », provenance non avérée, licence incertaine) n’est pas copiée : la fiche cite l’objet et pointe vers la page où l’image est en ligne (`usage: lien_seulement`, `lien_externe`) ; `motif_usage` dit pourquoi.

```yaml
objets:
  - id: app:…                 # id d’application, opaque
    description: ""           # ce que l’on voit, d’après la page source
    page_objet: null          # page de l’institution, si vérifiée
    image: ""                 # URL de la page de l’image
    licence_affichee: ""      # licence lue sur la page
    auteur_image: ""
    regime: ""                # sorte d’objet (tableau, objet conçu, matériau exposé…)
    parties: []               # parties nommées (#…) visées par les assertions
    droits: ""                # v2.6 : une ligne propre à l’objet : licence, auteur, usage (ex. « CC BY-SA 2.0, Jim Barton, image reproduite » ; « PD-Art, statut selon le pays, lien seulement ») ; la règle Q15 est dans la spec (X16), pas répétée ici
    credit:                   # v2.5 (X16) : ce que le site affiche dans « Droits et crédits »
      auteur: ""              # auteur de l’image (et de l’œuvre si distinct), tel que la page le donne
      licence: ""             # ex. CC BY-SA 4.0, CC0 1.0, domaine public (selon la page)
      source: ""              # ex. Wikimedia Commons, « Own work » ; geograph.org.uk ; musée
      url: ""                 # page de l’image
      url_telechargement: ""  # facultatif (série 20) : adresse du fichier original (Commons : upload.wikimedia.org), lue par l’API
      fichier: ""             # facultatif (série 20) : nom de fichier de l’image reproduite (identifiant de l’objet sans « app: », .jpg), sans chemin (série 23)
      date_verification: ""   # AAAA-MM-JJ
      mention_requise: ""     # mention exigée par la licence (CC BY-SA : titre, auteur, lien, licence et lien vers la licence, modifications) ; « aucune » pour CC0 ou domaine public
      usage: image_reproduite # v2.6 (Q15) : image_reproduite | lien_seulement
      lien_externe: ""        # lien seulement : page où l’image est en ligne (aucune copie) ; absent si image_reproduite
      motif_usage: ""         # pourquoi ce classement (licence lue, statut avéré ou non, provenance)
```

## Variantes de champs selon le patron

| Champ | P1 Qualité | P2 Relateur | P3 Épisode |
|---|---|---|---|
| porteur | 1 objet / partie / zone | 2+ relata, rôles | l’épisode (observateurs, cible, régime de perception) |
| espace | souvent ordinal | souvent ordinal (contraste) | — dans le premier cycle (types de régime réservés, spec §9.9) |
| paramètre | — | `dimension_comparee` : fixée par un spécialisé, libre pour le général (contraste) | — |
| condition_NA | pas de porteur étendu | moins de deux termes distincts (ex. une seule zone homogène) | pas d’observation |
| tendsToProduce | rare | possible, depuis une région | — |
| pertinence | attribuée *dans* un épisode (A6) | idem | l’épisode *porte* la pertinence |

Ne pas remplir les champs P2 sur une fiche P1 « pour faire complet ».

---

## Mini-jeu de reclassement (stock)

Pour chaque nom de v0.2, une seule case. Les noms v0.2 n’ont pas d’id : le résultat est une **table de correspondance** (nom v0.2 → id ou région v2), pas une dépréciation (spec §9.5).

| Verdict | Quand |
|---|---|
| **Type P1** | inhère à un porteur, espace de valeurs |
| **Type P2** | relie ≥ 2 termes (contraste et ses spécialisations, interpénétration) |
| **Type P3** | caractérise un épisode d’attention ; dans le premier cycle, verdict **Attente** (types attentionnels réservés, spec §9.9) |
| **Gestalt** | organisation d’ensemble d’une configuration : P1 seulement (A7). Si c’est une relation entre parties, c’est un relateur P2, pas une gestalt |
| **Région** | pôle ou étiquette (« symétrie / asymétrie », « focalisée / distribuée » sont des pôles, pas des types) — A2. Les noms de modes d’assemblage (juxtaposition, entrelacement) ne sont ni types ni régions : on décrit le joint par ses qualités (spec §9.7 A) |
| **Condition de perception** (alt. condition d’observation) | paramètre d’épisode, pas qualité d’objet (ex. « luminosité ambiante » v0.2) |
| **Facette** | vue (eidétique / chromatique) — pas une classe |
| **Consigne** | « il faut des centres forts » — hors cœur |
| **Doublon** | même identité qu’un type déjà là |
| **Attente** | pertinent, pas encore d’espace / d’identité stables |
| **Rejet** | jugement, émotion, marque, non ancré perceptuellement, échec au test de neutralité sans redéfinition possible |

---

*Document de travail — à utiliser pour les quatre pilotes, puis pour le reclassement v0.2.*
