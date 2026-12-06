#!/usr/bin/env python3
"""Comptes du lot de fiches, calculés depuis les fichiers (série 7, point d de la coordination).

Usage :
  python3 fiches/compte.py            affiche les comptes (bloc à recopier dans fiches/README.md)
  python3 fiches/compte.py --ecrire   réécrit les deux blocs entre leurs marqueurs (refuse si un marqueur manque ou est mal placé) :
                                      comptes (<!-- compte:debut --> … <!-- compte:fin -->) et tableau des conditions
                                      critiques par fiche (<!-- x12:debut --> … <!-- x12:fin -->, série 115)
  python3 fiches/compte.py --verifier vérifie que les deux blocs de fiches/README.md (comptes ; conditions critiques
                                      par fiche) sont identiques au calcul, et que les appels [[id]]
                                      sont complets (spec §9.7 P, point 4 bis), et qu'aucun prénom ni nom d'agent
                                      ne figure hors des fichiers autorisés (spec §13, v2.8), et que le rôle
                                      de chaque référence est dans la liste fermée ROLES_REFERENCES
                                      (PPP_FicheType.md, spec §9.7 P ; série 15), et qu'aucun id de référence
                                      n'est en double dans une fiche (série 97 bis) ; code 1 sinon
  python3 fiches/compte.py --noms     seulement le contrôle des noms (tout le dépôt sauf .git, local/ ; liste
                                      blanche NOMS_AUTORISES, §13 de la spec ; exceptions comptées, non signalées :
                                      docs/crash-test-0*.md, docs/guide-structure-ontologie.md, maquette/ ;
                                      noms lus dans PPP_NOMS, .noms-prives ou maquette/noms-prives.txt, absents de ce fichier)
  python3 fiches/compte.py --paliers  palier T35 de chaque fiche, avec ses raisons ; « mesure : à renseigner » si la
                                      rubrique mesure manque (série 53 bis : non bloquant, aucun changement de palier)

Rubrique mesure (série 53 bis, docs/proposition-rubrique-mesure.md) : si elle est présente, --verifier la contrôle
(valeurs fermées, ids de références, phrase fixe FR et EN, date si aucune_methode_robuste, id unique par méthode,
non_retenues bien formé) et signale les écarts comme « mesure (non bloquant) » : ni le code de sortie ni le palier
ne changent.

Règles de lecture (celles de fiches/README.md, « Avancement ») :
- état de travail : « bloquée » si bloque_par n'est pas vide ; sinon « en attente de la relecture explicative » si
  a_relire ou a_reconfirmer n'est pas vide ; sinon « exemple concret manquant » si un manque
  le dit ; sinon « explicabilité validée par la relecture explicative » ;
- « minimale » (origine C6) : introduit_en = 2.5 ;
- références : une fiche « a des références » si sa liste references n'est pas vide ; une référence distincte
  est comptée par son DOI ou son URL (à défaut, par sa citation) ;
- exemplaires : assertions non retirées de exemplaires.yaml (withdrawn ≠ oui), toutes modalités ; pour T35, seules
  comptent les assertions relues en relecture explicative (relecture_explicative.assertions, rien en attente) ; une
  assertion que son auteur a marquée comme discutable (`doute: oui`) ne compte pas pour le palier 1 (tout
  exemplaire reste contestable au sens du §13 : ce n'est pas ce que dit `doute`) ;
- palier de première publication (spec X17 ; T35, tranché le 2026-10-11, QUESTIONS-A-TRANCHER.md).
Le script lit fiches/*.yaml (et, pour les noms, les fichiers texte du dépôt) ; il n'écrit rien.
"""
import glob, os, sys
import yaml

FD = os.path.dirname(os.path.abspath(__file__))
SKIP = {'familles.yaml', 'exemplaires.yaml'}

def charger():
    fiches = {}
    for f in sorted(glob.glob(os.path.join(FD, '*.yaml'))):
        if os.path.basename(f) in SKIP:
            continue
        d = yaml.safe_load(open(f, encoding='utf-8'))
        fiches[d['id']] = d
    ex = yaml.safe_load(open(os.path.join(FD, 'exemplaires.yaml'), encoding='utf-8'))
    return fiches, ex

def en_attente(d):
    v = d.get('relecture_explicative') or {}
    return bool(d.get('a_relire')) or bool(v.get('a_reconfirmer'))

def etat(d):
    """État de travail (fiches/README.md, « Avancement ») ; « en attente de la relecture explicative » passe avant les états validés."""
    if d.get('bloque_par'):
        return 'bloquée'
    if en_attente(d):
        return 'en attente de la relecture explicative'
    if 'exemple concret' in ' '.join(d.get('manques') or []):
        return 'exemple concret manquant'
    return 'explicabilité validée'

def assertions_relues(ex):
    """Assertions relues (relecture explicative) et sans rien en attente dans exemplaires.yaml (T35, condition c)."""
    v = ex.get('relecture_explicative') or {}
    relues = set(v.get('assertions') or [])
    attente = set()
    for e in (v.get('a_relire') or []) + (v.get('a_valider') or []) + (v.get('a_reconfirmer') or []) + (ex.get('a_relire') or []):   # a_valider : ancien nom (avant la série 12)
        if isinstance(e, dict) and e.get('assertion'):
            attente.add(e['assertion'])
        elif isinstance(e, str):
            attente.update(x for x in relues if x in e)
    return relues - attente

def discutable(a):
    """Exemplaire marqué comme discutable par son auteur (champ `doute: oui` de exemplaires.yaml, v2.6, T35)."""
    return str(a.get('doute', 'non')).lower() in ('oui', 'true')

# --- X17, exemplaires selon le sens (amendements des séries 34 et 43, à relire) -----------------------------------------------
# Toucher seul et odorat : l'exemplaire est l'objet décrit (épisode qui n'est pas une image : ni `screen`, ni `printedImage`, ni `recording` ;
# objet avec photo d'identification et descriptif) ; une photo ne compte jamais. Ouïe : un enregistrement cité compte (`presentation: recording`),
# pour l'acuité seulement avec un casque ou des enceintes déclarés (restitution en note d'épisode, spec §9.7 H) ; à défaut, l'objet décrit.
# Aucun type de la force du son n'existe à ce jour (un enregistrement n'y compterait jamais).
SENS_MODALITES = {'toucher': 'toucher', 'audition': 'ouie', 'odorat': 'odorat'}
MODALITE_DU_SENS = {v: k for k, v in SENS_MODALITES.items()}
MENTIONS_SENS = {'toucher': 'exemplaires à toucher : la photo ne montre pas la qualité',   # textes de la spec (X17), lus tels quels par le site
                 'ouie': 'exemplaires à écouter : la photo ne montre pas la qualité',
                 'odorat': 'exemplaires à sentir : la photo ne montre pas la qualité'}
PRESENTATIONS_IMAGE = ('screen', 'printedImage')
ACUITE_RESTITUTION = {'ppp:soundSharpness': ('casque', 'enceinte')}   # acuité : restitution déclarée (le haut-parleur d'un téléphone ne suffit pas)

def sens(d):
    """'toucher', 'ouie' ou 'odorat' pour un type d'un seul de ces sens (champ `modalites`), sinon None (règles de la photo)."""
    m = [str(x) for x in d.get('modalites') or []]
    return SENS_MODALITES.get(m[0]) if len(m) == 1 else None

def objet_decrit(o):
    """Objet décrit : photo d'identification (`image`) et descriptif (`description`) renseignés."""
    return bool(str(o.get('description') or '').strip()) and bool(str(o.get('image') or '').strip())

def maniere(a, d, ex):
    """Pour un type d'un seul sens (toucher, ouïe, odorat) : 'enregistrement', 'objet' ou None (l'exemplaire ne compte pas) ;
    pour les autres types : 'photo' (règles inchangées)."""
    s = sens(d)
    if not s:
        return 'photo'
    ep = next((e for e in ex.get('episodes') or [] if e.get('id') == a.get('inEpisode')), {}) or {}
    mods = [str(x) for x in (a.get('modality') if isinstance(a.get('modality'), list) else [a.get('modality')]) + list(ep.get('usesModality') or []) if x]
    if MODALITE_DU_SENS[s] not in mods:
        return None
    pres = str((ep.get('observedUnder') or {}).get('presentation') or 'unknown')
    if pres == 'recording':
        if s != 'ouie':
            return None
        mots = ACUITE_RESTITUTION.get(d['id'])
        if mots and not any(m in ' '.join(str(ep.get(k) or '') for k in ('note', 'note_distance')).lower() for m in mots):
            return None
        return 'enregistrement'
    if pres in PRESENTATIONS_IMAGE:
        return None
    objets = {o['id']: o for o in ex.get('objets') or []}
    return 'objet' if objet_decrit(objets.get(objet_de(a), {})) else None

def exemplaires(d, ex, relues_seulement=False, sans_discutables=False):
    """Assertions non retirées du type ; options : seulement relues en relecture explicative, sans celles marquées `doute: oui`.
    Pour un type du toucher seul, de l'ouïe ou de l'odorat, seuls comptent les exemplaires admis par X17 (maniere())."""
    rel = assertions_relues(ex)
    out = []
    for a in ex['assertions']:
        if str(a.get('withdrawn', 'non')) == 'oui' or a['assertedType'] != d['id']:
            continue
        if sens(d) and not maniere(a, d, ex):
            continue
        if relues_seulement and a['id'] not in rel:
            continue
        if sans_discutables and discutable(a):
            continue
        out.append(a)
    return out

def regions_illustrees(d, ex, **kw):
    cles = [r['cle'] for r in (d.get('espace_valeurs') or {}).get('regions') or []]
    vues = {a['inRegion'].split('/')[-1] for a in exemplaires(d, ex, **kw)}
    return [c for c in cles if c in vues], cles

def ecart_montre(d, ill):
    """Deux régions illustrées non voisines : rangs séparés d'au moins une région (échelle ordinale),
    ou deux régions non déclarées voisines (échelle nominale)."""
    ev = d.get('espace_valeurs') or {}
    if ev.get('echelle') == 'nominale':
        vois = {frozenset(p) for p in ev.get('voisinages') or []}
        return any(frozenset((x, y)) not in vois for i, x in enumerate(ill) for y in ill[i + 1:])
    rang = {r['cle']: r.get('rang') for r in ev.get('regions') or []}
    rs = [rang[c] for c in ill if rang.get(c) is not None]
    return len(rs) >= 2 and max(rs) - min(rs) >= 2

def objet_de(a):
    about = a['about']
    part = about if isinstance(about, str) else about[0]['relatum']
    return part.split('#')[0]

# --- X17, série 90 : substituts d'exemplaires par sens (décisions de l'éditeur du projet du 2026-11-02 et choix de relecture) -----------------
# Choix de relecture (2026-12-02) : seuls les épisodes à réaliser dont la modalité propre est le
# toucher, l'odorat ou l'ouïe (à défaut d'enregistrement) tiennent lieu d'exemplaire ; un épisode
# à l'écran ou à la vue ne compte jamais pour le palier. Pour un type qui se perçoit aussi par
# la vue, ces substituts ne s'ajoutent aux régions que s'il existe au moins un exemplaire relu,
# réellement observé, dans exemplaires.yaml ; des substituts seuls ne publient jamais un type
# visible, parce qu'une photo sous licence peut y servir d'exemplaire. Les repères du goût ne changent pas.
SENS_EPISODES = ('toucher', 'odorat', 'audition')   # audition : à défaut d'enregistrement relu (l'union région par région revient à « à défaut »)
MENTION_A_REALISER = 'exemples à réaliser : épisodes proposés, pas encore observés'
MENTION_REPERES_GOUT = 'repères de région : solutions à goûter, pas des exemplaires d’aliments'

def region_attendue(e):
    """Région prédite d'un épisode à réaliser (`region_attendue` ; `region` accepté, forme du commit 42e5c50)."""
    return e.get('region_attendue', e.get('region'))

def modalite_episode(e):
    """Modalité propre d'un épisode à réaliser : 'toucher', 'odorat' ou 'audition', sinon None.
    Champ explicite s'il est présent (`modality`, `usesModality`, `modalite`) ; sinon les conditions
    de l'épisode. Un épisode à l'écran ou à la vue rend None : il ne compte pas pour le palier
    (choix de relecture (2026-12-02))."""
    for key in ('modality', 'usesModality', 'modalite'):
        v = e.get(key)
        if v:
            vals = [str(x) for x in (v if isinstance(v, list) else [v]) if x]
            if 'ouie' in vals or 'ouïe' in vals:
                return 'audition'
            sens_ep = [x for x in vals if x in SENS_EPISODES]
            if len(sens_ep) == 1:
                return sens_ep[0]
            if 'vision' in vals or 'vue' in vals:
                return None
            return sens_ep[0] if sens_ep else None
    cond = e.get('conditions') or {}
    pres = str(cond.get('presentation') or '')
    if pres in PRESENTATIONS_IMAGE:
        return None
    if pres == 'recording':
        return 'audition'
    # goût : pas un substitut d'épisode (les repères de région restent)
    if any(cond.get(k) for k in ('temperature_bouchee', 'avant', 'moment')):
        return None
    if cond.get('exposition') or cond.get('nez') or cond.get('air'):
        return 'odorat'
    if cond.get('geste') or cond.get('temperature_objet'):
        return 'toucher'
    if pres in ('inHand', 'tableTop') and 'fermés' in str(cond.get('yeux') or ''):
        return 'toucher'
    if cond.get('production') or cond.get('bruit_de_fond'):
        return 'audition'
    return None

def episodes_a_realiser(d, sans_discutables=False):
    """Épisodes proposés « à réaliser » dont la modalité propre est le toucher, l'odorat
    ou l'ouïe (à défaut d'enregistrement). Un épisode à l'écran ou à la vue est exclu
    (choix de relecture (2026-12-02)). Comptés seulement si la fiche est relue (c)."""
    if not set(d.get('modalites') or []) & set(SENS_EPISODES):
        return []
    cles = {r['cle'] for r in (d.get('espace_valeurs') or {}).get('regions') or []}
    out = []
    for e in d.get('episodes_a_realiser') or []:
        if e.get('realisation') != 'a_realiser' or region_attendue(e) not in cles or not e.get('objet'):
            continue
        if modalite_episode(e) not in SENS_EPISODES:
            continue
        if sans_discutables and discutable(e):
            continue
        out.append(e)
    return out

def regions_episodes_substituts(d, ex, sans_discutables=False):
    """Régions couvertes par des épisodes à réaliser qui tiennent lieu d'exemplaire.
    Pour un type aussi visible, ensemble vide s'il n'existe pas au moins un exemplaire
    relu, réellement observé (choix de relecture (2026-12-02)). Les repères du goût
    ne passent pas par cette fonction."""
    if 'vision' in (d.get('modalites') or []) and not exemplaires(d, ex, relues_seulement=True):
        return set()
    return {region_attendue(e) for e in episodes_a_realiser(d, sans_discutables=sans_discutables)}

def preparation_complete(d, r):
    """Goût : repère de région dont la préparation est déclarée (substance, concentration, solvant, température) et sourcée
    par des références de la fiche dont aucune n'est « non vérifiée » (choix de relecture (2026-11-02))."""
    p = r.get('preparation') or {}
    if not all(p.get(k) for k in ('substance', 'concentration', 'solvant', 'temperature', 'source')):
        return False
    refs = {x.get('id'): x for x in d.get('references') or []}
    return all(i in refs and refs[i].get('statut_verification') != 'non vérifiée' for i in p['source'])

def reperes_gout(d, sans_discutables=False):
    """Régions d'un type du Goût dont le repère est calé ; sans_discutables : sans les repères marqués `doute: oui` (comme un épisode, palier 2 seulement ; choix de relecture (2026-11-02))."""
    if 'bouche' not in (d.get('modalites') or []):
        return []
    return [r['cle'] for r in (d.get('espace_valeurs') or {}).get('regions') or []
            if preparation_complete(d, r) and not (sans_discutables and discutable(r.get('preparation') or {}))]

def palier(d, ex):
    """X17 (T35, tranché) : 'publiable', 'publiable avec exemplaires incomplets' ou 'pas publiable',
    les raisons, et la mention à afficher s'il y a lieu."""
    raisons = []
    regs = (d.get('espace_valeurs') or {}).get('regions') or []
    for k in ('définition', 'question_attentionnelle', 'contre_exemple'):
        if not d.get(k):
            raisons.append(k + ' manquant')
    if not regs or not all(r.get('repere') for r in regs):
        raisons.append('repères manquants')
    ids_e = {e.get('id') for e in d.get('enonces_testables') or []}
    if d['id'] != 'ppp:perceptualContrast' and not {'E1', 'E4'} <= ids_e:
        raisons.append('énoncés E1 ou E4 non déclarés')
    if d.get('bloque_par'):
        raisons.append('bloquée (' + ', '.join(map(str, d['bloque_par'])) + ')')
    if en_attente(d):
        raisons.append('champs à valider ou à re-confirmer par la relecture explicative')
    rs = str(d.get('references_statut') or '')
    if not (d.get('references') or rs.lower().startswith('aucune source trouvée')) or rs == 'à renseigner':
        raisons.append('références à renseigner')
    if any(r.get('statut_verification') == 'non vérifiée' for r in d.get('references') or []):
        raisons.append('référence non vérifiée')
    # (f) exemplaires : seuls comptent les exemplaires relus en relecture explicative (c)
    ill2, cles = regions_illustrees(d, ex, relues_seulement=True)
    # substituts : épisodes filtrés sur leur modalité propre ; pour un type aussi visible,
    # seulement à côté d'un exemplaire relu réellement observé. Les repères du goût ne changent pas.
    sub2 = regions_episodes_substituts(d, ex) | set(reperes_gout(d))   # série 90, précisée le 2026-12-02
    ill2 = [c for c in cles if c in set(ill2) | sub2]
    if not ill2:
        n_tous = len(exemplaires(d, ex))
        _s = {'toucher': ' à toucher (objet décrit)', 'ouie': ' à écouter (enregistrement cité ou objet décrit)', 'odorat': ' à sentir (objet décrit)'}.get(sens(d), '')
        raisons.append(('aucun exemplaire relu' if n_tous else 'aucun exemplaire') + _s)
    if raisons:
        return 'pas publiable', raisons, None
    # palier 1 : exemplaires relus que leur auteur n'a pas marqués comme discutables, dans deux régions non voisines ; une image reproduite, sinon mention
    forts = exemplaires(d, ex, relues_seulement=True, sans_discutables=True)
    vrais1 = {a['inRegion'].split('/')[-1] for a in forts}
    sub1 = regions_episodes_substituts(d, ex, sans_discutables=True) | set(reperes_gout(d, sans_discutables=True))
    ill1 = [c for c in cles if c in vrais1 | sub1]
    substitut = (MENTION_REPERES_GOUT if reperes_gout(d) else MENTION_A_REALISER) if (set(ill2) - {a['inRegion'].split('/')[-1] for a in exemplaires(d, ex, relues_seulement=True)}) else None
    if ecart_montre(d, ill1):
        objets = {o['id']: o for o in ex['objets']}
        if sens(d):   # (g) pour le toucher, l'ouïe et l'odorat : la mention du sens remplace l'image reproduite (un enregistrement cité n'en a pas besoin)
            m_sens = None if sens(d) == 'ouie' and all(maniere(a, d, ex) == 'enregistrement' for a in forts) else MENTIONS_SENS[sens(d)]
            return 'publiable', [], (substitut or m_sens)   # la mention des épisodes à réaliser prime sur celle du sens
        repro = any((objets.get(objet_de(a), {}).get('credit') or {}).get('usage') == 'image_reproduite' for a in forts)
        return 'publiable', [], (substitut or (None if repro else 'exemplaires en lien seulement'))
    f = lambda L: ', '.join(L) or 'aucune'
    par = 'des exemplaires relus ou leurs substituts (X17, série 90)' if substitut else 'des exemplaires relus'
    pourquoi = ['écart non montré au palier 1 : régions illustrées par %s : %s ; dont non marquées discutables (`doute`) : %s (sur %d régions)' % (par, f(ill2), f(ill1), len(cles))]
    return 'publiable avec exemplaires incomplets', pourquoi, substitut

# --- appels [[id]] (spec §9.7 P, point 4 bis) ---------------------------------------
import re
ALIAS = {'NCS Colour AB': ['NCS'], 'Office québécois de la langue française': ['OQLF'], 'Académie française': ['Académie française'],
         'ISO 2813:2014': ['ISO 2813'], 'ASTM D523-14': ['ASTM D523'], 'ASTM D1003-21': ['ASTM D1003'],
         'CIE S 017:2020': ["vocabulaire international de l'éclairage", 'CIELAB'], 'CIE': ['CIE']}


# --- rubrique mesure (série 53 bis ; docs/proposition-rubrique-mesure.md) : contrôles non bloquants -------------------
MESURE_ETATS = ('methodes', 'aucune_methode_robuste')
MESURE_PROXIMITES = ('proche', 'indirecte')
MESURE_PHRASE_FR = ('Les régions de cette fiche restent perceptives : elles décrivent ce qu’un observateur voit, entend, sent ou touche '
                    'dans les conditions déclarées. Une mesure associée peut éclairer une observation, mais elle ne définit pas les '
                    'bornes des régions et ne remplace pas l’examen.')
MESURE_PHRASE_EN = ('The regions of this entry remain perceptual: they describe what an observer sees, hears, smells or feels by touch '
                    'under the declared conditions. An associated measurement can inform an observation, but it does not set the '
                    'boundaries of the regions and does not replace examination.')

def controle_mesure(i, d):
    """Écarts de la rubrique mesure d'une fiche (liste de messages ; vide si la rubrique manque ou est conforme)."""
    import re
    m = d.get('mesure')
    if m is None:
        return []
    if not isinstance(m, dict):
        return ['mesure n’est pas un objet']
    out = []
    ids_refs = {r.get('id') for r in d.get('references') or []}
    etat = m.get('etat')
    if etat not in MESURE_ETATS:
        out.append('etat « %s » hors des valeurs fermées (%s)' % (etat, ', '.join(MESURE_ETATS)))
    meth = m.get('methodes') or []
    if etat == 'methodes' and not meth:
        out.append('etat methodes sans aucune méthode')
    if etat == 'aucune_methode_robuste':
        if meth:
            out.append('etat aucune_methode_robuste avec des méthodes')
        if not re.search(r'\d{4}-\d{2}-\d{2}', str(m.get('synthese') or '')):
            out.append('aucune_methode_robuste sans date de recherche (AAAA-MM-JJ) dans la synthèse')
    if not m.get('synthese'):
        out.append('synthese manquante')
    if m.get('regions_indispensables') != MESURE_PHRASE_FR:
        out.append('phrase fixe FR absente ou différente (regions_indispensables)')
    pe = os.path.join(FD, 'en', i.split(':', 1)[-1] + '.yaml')
    en = (yaml.safe_load(open(pe, encoding='utf-8')) if os.path.exists(pe) else None) or {}
    e = (en.get('mesure.regions_indispensables') or {}).get('en')
    if e != MESURE_PHRASE_EN:
        out.append('phrase fixe EN absente ou différente (fiches/en/%s.yaml, mesure.regions_indispensables)' % i.split(':', 1)[-1])
    vus = set()
    for k, x in enumerate(meth, 1):
        mid = x.get('id') if isinstance(x, dict) else None
        if not mid:
            out.append('méthode n° %d sans id' % k)
        elif mid in vus:
            out.append('id de méthode en double : %s' % mid)
        vus.add(mid)
        if not isinstance(x, dict):
            continue
        if x.get('proximite') not in MESURE_PROXIMITES:
            out.append('méthode %s : proximite « %s » hors des valeurs fermées (%s)' % (mid, x.get('proximite'), ', '.join(MESURE_PROXIMITES)))
        for c in ('nom', 'grandeur', 'unite_ou_echelle', 'ecart', 'conditions', 'statut_lecture'):
            if not x.get(c):
                out.append('méthode %s : %s manquant' % (mid, c))
        for r in x.get('references') or []:
            if r not in ids_refs:
                out.append('méthode %s : référence %s absente de references' % (mid, r))
        if not x.get('references'):
            out.append('méthode %s : aucune référence' % mid)
    for k, x in enumerate(m.get('non_retenues') or [], 1):
        if not isinstance(x, dict):
            out.append('non_retenues n° %d mal formé' % k)
            continue
        for c in ('nom', 'raison', 'statut_lecture'):
            if not x.get(c):
                out.append('non_retenues n° %d : %s manquant' % (k, c))
        for r in x.get('references') or []:
            if r not in ids_refs:
                out.append('non_retenues n° %d : référence %s absente de references' % (k, r))
    return out

def _noms(c):
    for k, v in ALIAS.items():
        if c.startswith(k):
            return v
    m = re.match(r"\s*([^,(]+?)\s*[,(.]", c)
    return [m.group(1).strip() if m else c.split()[0]]

def _annee(c):
    y = re.search(r"\((\d{4})", c) or re.search(r"(1[89]\d\d|20\d\d)", c)
    return y.group(1) if y else None

# Liste fermée des rôles de référence (PPP_FicheType.md, champ `role` ; spec §9.7 P ; série 15).
ROLES_REFERENCES = ('fonde', 'alimente', 'discute', 'contraste')

def roles_hors_liste(d):
    """Références de la fiche dont le rôle n'est pas dans ROLES_REFERENCES : liste de (id de la référence, rôle)."""
    return [(r.get('id', '?'), r.get('role')) for r in (d.get('references') or []) if r.get('role') not in ROLES_REFERENCES]

def references_en_double(d):
    """Ids de référence présents plus d'une fois dans la liste references de la fiche (série 97 bis) : liste triée."""
    vus, doubles = set(), set()
    for r in (d.get('references') or []):
        rid = r.get('id')
        if rid in vus:
            doubles.add(rid)
        vus.add(rid)
    return sorted(doubles, key=str)

def appels_manquants(d):
    """Toute mention nominative d'une référence dans etat_de_l_art et les note… a son appel [[id]] après sa première mention."""
    refs = d.get('references') or []
    out, noms = [], {}
    for r in refs:
        for n in _noms(r['citation']):
            noms.setdefault(n, []).append(r['id'])
    for k, t in d.items():
        if not isinstance(t, str) or not (k == 'etat_de_l_art' or k.startswith('note')):
            continue
        for r in refs:
            for n in _noms(r['citation']):
                ambigu, y = len(noms[n]) > 1, _annee(r['citation'])
                if ambigu and not y:
                    continue
                pat = re.escape(n) + r"\b" + ((r"[^()\[]{0,90}?" + y) if ambigu else '')
                def coauteur(x):
                    w = re.search(r"([A-ZÀ-Ý][\wÀ-ÿ'’-]+)(?:,? [\wÀ-ÿ'’-]+)*\s+(?:et|&)\s+(?:de\s+)?$", t[max(0, x.start() - 60):x.start()])
                    return bool(w) and any(o['id'] != r['id'] and w.group(1) in o['citation'] and n in o['citation'] for o in refs)
                m = next((x for x in re.finditer(pat, t) if not coauteur(x)), None)
                if not m:
                    continue
                j = t.find('[[%s]]' % r['id'], m.start())
                if j < 0 or j - m.end() > 160:
                    out.append((k, r['id'], t[m.start():m.end() + 30]))
                for x in re.findall(r'\[\[([^\]]*)\]\]', t):
                    if x not in [z['id'] for z in refs]:
                        out.append((k, x, 'id inconnu'))
                break
    return sorted(set(out))

def verifier_sens():
    """--verifier : règles X17 du toucher, de l'ouïe et de l'odorat sur des cas fabriqués (aucune donnée réelle) ; mentions lues dans la spec."""
    fautes = []
    obj = {'id': 'o:decrit', 'description': 'bloc de bois, 5 cm', 'image': 'https://exemple.org/p.jpg'}
    nu = {'id': 'o:nu', 'description': '', 'image': 'https://exemple.org/p.jpg'}
    eps = [{'id': 'e:%s' % p_, 'usesModality': [m_], 'observedUnder': {'presentation': p_}, 'note': n_} for p_, m_, n_ in
           (('inHand', 'toucher', ''), ('screen', 'toucher', ''), ('tableTop', 'odorat', ''), ('screen', 'odorat', ''))]
    eps += [{'id': 'e:rec-casque', 'usesModality': ['audition'], 'observedUnder': {'presentation': 'recording'}, 'note': 'écouté au casque'},
            {'id': 'e:rec-tel', 'usesModality': ['audition'], 'observedUnder': {'presentation': 'recording'}, 'note': 'haut-parleur d’un téléphone'},
            {'id': 'e:screen-vue', 'usesModality': ['vision'], 'observedUnder': {'presentation': 'screen'}, 'note': ''}]
    ex_ = {'objets': [obj, nu], 'episodes': eps}
    cas = [('ppp:t', ['toucher'], 'e:inHand', 'o:decrit', 'objet'), ('ppp:t', ['toucher'], 'e:screen', 'o:decrit', None),
           ('ppp:t', ['toucher'], 'e:inHand', 'o:nu', None), ('ppp:t', ['toucher'], 'e:rec-casque', 'o:decrit', None),
           ('ppp:o', ['odorat'], 'e:tableTop', 'o:decrit', 'objet'), ('ppp:o', ['odorat'], 'e:screen', 'o:decrit', None),
           ('ppp:s', ['audition'], 'e:rec-tel', 'o:nu', 'enregistrement'), ('ppp:soundSharpness', ['audition'], 'e:rec-tel', 'o:nu', None),
           ('ppp:soundSharpness', ['audition'], 'e:rec-casque', 'o:nu', 'enregistrement'), ('ppp:v', ['vision'], 'e:screen-vue', 'o:nu', 'photo'),
           ('ppp:vt', ['vision', 'toucher'], 'e:screen-vue', 'o:nu', 'photo')]
    for tid, mods, ep, ob, attendu in cas:
        a = {'id': 'a', 'about': ob, 'inEpisode': ep, 'modality': None}
        r = maniere(a, {'id': tid, 'modalites': mods}, ex_)
        if r != attendu:
            fautes.append('X17, exemplaire selon le sens : %s %s, épisode %s, objet %s : %s au lieu de %s' % (tid, mods, ep, ob, r, attendu))
    # la mention des épisodes à réaliser prime sur celle du sens : copie de hardnessToTouch sans a_relire ni bloque_par
    import copy
    fiches_, exr = charger()
    if 'ppp:hardnessToTouch' in fiches_:
        d_ = copy.deepcopy(fiches_['ppp:hardnessToTouch']); d_['a_relire'] = []; d_['bloque_par'] = []
        r_ = palier(d_, exr)
        if r_[0] != 'publiable' or r_[2] != MENTION_A_REALISER:
            fautes.append('toucher avec épisodes à réaliser (hardnessToTouch, copie sans a_relire ni bloque_par) : %s, mention %r au lieu de %r' % (r_[0], r_[2], MENTION_A_REALISER))
    spec = os.path.join(os.path.dirname(FD), 'PPP_Specification.md')
    if os.path.exists(spec):
        t = ' '.join(open(spec, encoding='utf-8').read().split())
        for m in ('« exemplaires à toucher : la photo ne montre pas la qualité »', '« exemplaires à écouter »', '« à sentir : la photo ne montre pas la qualité »'):
            if m not in t:
                fautes.append('mention de la spec (X17) introuvable : %s' % m)
    return fautes

def motifs_blocage(ids, fiches):
    """Bloc du README : chaque fiche bloquée avec son motif court (série 90 quater, choix de relecture (2026-11-02))."""
    out = []
    for i in sorted(ids):
        m = str((fiches[i].get('bloque_par') or [''])[0])
        t = re.match(r'([TC])\d', m)
        if t:
            motif = 'par une question à trancher' if t.group(1) == 'T' else 'par une question des crash tests'   # série 115 : aucun code dans le README
        elif m.startswith('affichage'):
            motif = 'en attente de l’%s' % m.split(' : ')[0]
        else:
            motif = 'par : %s' % m.split(' : ')[0]
        out.append('`%s` %s' % (i.replace('ppp:', ''), motif))
    return ', '.join(out) or '—'


def bloc():
    fiches, ex = charger()
    n = len(fiches)
    etats = {}
    for i, d in fiches.items():
        etats.setdefault(etat(d), []).append(i)
    minimales = sorted(i for i, d in fiches.items() if str(d.get('introduit_en')) == '2.5')
    avec_refs = sorted(i for i, d in fiches.items() if d.get('references'))
    sans_refs = sorted(set(fiches) - set(avec_refs))
    distinctes, statuts = {}, {}
    for d in fiches.values():
        for r in d.get('references') or []:
            k = (r.get('doi_ou_url') or r['citation']).strip().lower()
            distinctes.setdefault(k, r.get('statut_verification'))
    for s in distinctes.values():
        statuts[s] = statuts.get(s, 0) + 1
    attente = sorted(i for i, d in fiches.items() if en_attente(d))
    sans_ex = sorted(i for i, d in fiches.items() if not regions_illustrees(d, ex)[0])
    paliers = {}
    for i, d in fiches.items():
        paliers.setdefault(palier(d, ex)[0], []).append(i)
    c = lambda L: ', '.join('`%s`' % x.replace('ppp:', '') for x in sorted(L)) or '—'
    pl = lambda k, sg, plu: '%d %s' % (k, sg if k == 1 else plu)   # accord : « 1 bloquée », « 1 fiche » (série 48 bis)
    lignes = [
        '<!-- compte:debut (calculé par fiches/compte.py ; ne pas corriger à la main) -->',
        '- **%d fiches de type actives** ; **%d sans point bloquant** (`bloque_par` vide) : %d à explicabilité validée par la relecture explicative (%s), %d au langage courant validé avec exemple concret manquant (%s), %d en attente de la relecture explicative (champs à valider ou à re-confirmer : %s) ; **%s** : %s ; dont **%d minimales** (créées en 2.5 à partir des verdicts des crash tests 01 et 02) : %s.'
        % (n, n - len(etats.get('bloquée', [])), len(etats.get('explicabilité validée', [])), c(etats.get('explicabilité validée', [])),
           len(etats.get('exemple concret manquant', [])), c(etats.get('exemple concret manquant', [])),
           len(etats.get('en attente de la relecture explicative', [])), c(etats.get('en attente de la relecture explicative', [])),
           pl(len(etats.get('bloquée', [])), 'bloquée', 'bloquées'), motifs_blocage(etats.get('bloquée', []), fiches), len(minimales), c(minimales)),
        '- **Références** : %d fiches sur %d en ont (%d références distinctes, comptées par DOI ou URL : %s) ; sans référence : %s.'
        % (len(avec_refs), n, len(distinctes), ', '.join('%d %s' % (v, k) for k, v in sorted(statuts.items())), c(sans_refs)),
        '- **Relecture explicative en attente** (`a_relire` ou `a_reconfirmer` non vides), bloquées comprises : %s (%s).' % (pl(len(attente), 'fiche', 'fiches'), c(attente)),
        '- **Sans aucun exemplaire** : %s (%s).' % (pl(len(sans_ex), 'fiche', 'fiches'), c(sans_ex)),
        '- **Fiches publiques (règle de première publication, paliers 1 et 2)** : %d fiches publiques (%s) ; publiable : %s ; publiable avec exemplaires incomplets : %s ; pas publiable : %d fiches (détail : `python3 fiches/compte.py --paliers`).'
        % (len(publiques(paliers)), c(publiques(paliers)), c(paliers.get('publiable', [])), c(paliers.get('publiable avec exemplaires incomplets', [])), len(paliers.get('pas publiable', []))),
        ligne_familles(fiches),
        ligne_statuts(fiches),
        '<!-- compte:fin -->',
    ]
    return '\n'.join(lignes), fiches, ex

def ligne_familles(fiches):
    """Familles de lecture (fiches/familles.yaml, série 12) : types par famille, types sans famille, introductions en attente de relecture."""
    fam = yaml.safe_load(open(os.path.join(FD, 'familles.yaml'), encoding='utf-8'))['familles']
    ranges = [t for f in fam for t in f.get('types') or []]
    sans = sorted(set(fiches) - set(ranges))
    attente = [f['cle'] for f in fam if f.get('a_relire') or f.get('a_valider') or (f.get('relecture_explicative') or {}).get('a_reconfirmer')]
    return '- **Familles de lecture** : %d (%s) ; types sans famille : %s ; introduction en attente de la relecture explicative : %s.' % (
        len(fam), ', '.join('`%s` %d %s' % (f['cle'], len(f.get('types') or []), 'type' if len(f.get('types') or []) <= 1 else 'types') for f in fam),
        ', '.join('`%s`' % x.replace('ppp:', '') for x in sans) or '—', ', '.join('`%s`' % x for x in attente) or '—')

# Fiches publiques (série 10, décision de l'éditeur du projet relayée par la coordination) : les fiches des paliers 1 et 2
# de X17. Le calcul reste fait depuis les fiches ; la liste attendue sert seulement de contrôle : --verifier signale un écart
# (fiche en plus ou en moins) sans corriger le calcul.
# Série 19 : `perceivedSize` revient dans la liste (quatrième cran relu ; sortie en série 17, a_relire non vide, X17).
# Série 21 : `hue` sortie de la liste le temps de reconfirmer son seul exemplaire, ppp-a:pilote-0601 (note et source réécrites
# après le changement d'image du Carré rouge) ; série 22 : 0601 reconfirmée, `hue` revient.
# Série 44 quater : publication libérale (X17, décision de l'éditeur du projet du 2026-10-14) ; neuf fiches du groupe A entrent
# (exemplaires validés par la relecture) ; série 44 quinquies : jointSpacing entre (1603 et 1604 relues) ; textureContrast reste hors de la liste.
# 2026-10-14 : douze fiches entrent (leurs assertions sont validées par la relecture).
# Série 67 : `localIrregularity` sort de la liste le temps de la relecture explicative de sa portée élargie à la masse (a_relire non vide, X17).
# Série 67 bis : `localIrregularity` revient dans la liste (portée élargie relue et validée par la relecture explicative, a_relire vide, X17).
# Série 89 : `textureContrast` entre (statut_note et mesure relus, choix de relecture du 2026-11-02 ; a_relire vide, X17) : 30 fiches.
# Série 90 : `palier` compte aussi les épisodes « à réaliser » (toucher, odorat ; ouïe à défaut) et les repères du Goût à préparation déclarée et sourcée (X17) ; aucune fiche n'entre (a_relire non vide) : 30 fiches.
# Série 92 : `perceivedWeight` entre (affichage des épisodes à réaliser en place, `bloque_par` retiré, choix de relecture (2026-11-02)) : 31 fiches.
# Série 95 : `pitchClarity` entre (relecture explicative du 2026-11-03, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-03)) : 32 fiches.
# Série 96 : `perceivedPitch` entre (relecture explicative du 2026-11-03, a_relire et bloque_par vides, épisodes à réaliser, X17 ; choix de relecture (2026-11-03)) : 33 fiches.
# Série 101 : `soundAttack` entre (relecture explicative du 2026-11-06, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-06)) : 34 fiches.
# Série 103 : `soundSharpness` entre (relecture explicative du 2026-11-09, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-09)) : 35 fiches.
# Série 104 : `soundDecay` entre (relecture explicative du 2026-11-09, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-09)) : 36 fiches.
# Série 105 : `hardnessToTouch` entre (relecture explicative du 2026-11-11, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-11)) : 37 fiches.
# Série 110 : `odourIntensity` entre (relecture explicative du 2026-11-12, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-12)) : 38 fiches.
# Série 111 : `odourCharacter` entre (relecture explicative du 2026-11-14, a_relire vide, épisodes à réaliser, X17 ; choix de relecture (2026-11-14)) : 39 fiches.
# Série 113 : `bitterness` entre (relecture explicative du 2026-11-15, a_relire vide, repères de région du goût, X17 ; choix de relecture (2026-11-15)) : 40 fiches.
# Série 144 : `astringency` entre (relecture explicative du 2026-11-30, a_relire vide, repères de région du goût, X17 ; choix de relecture (2026-11-30)) : 41 fiches.
# Série 152 bis : `flavourDominance` entre (relecture explicative du 2026-12-04 corrigée, a_relire et a_reconfirmer vides, repères de région du goût, X17 ; choix de relecture (2026-12-04)) : 42 fiches.
FICHES_PUBLIQUES_ATTENDUES = {'hue', 'lightness', 'lightnessContrast', 'perceivedSize', 'perceptualDensity', 'texture',
                              'textureDirectionality', 'distribution', 'hueContrast', 'hueCount', 'hueRange', 'jointLevelOffset',
                              'jointSpacing', 'perceptualContrast', 'saturation', 'scaleContrast', 'surfaceGloss',
                              'contour', 'lightnessRange', 'saturationRange', 'symmetry', 'translucency', 'curvature',
                              'outlineIndentation', 'negativeSpace', 'localIrregularity', 'partNesting', 'subsurfaceDepth', 'perceivedDepth',
                              'textureContrast', 'perceivedWeight', 'pitchClarity', 'perceivedPitch', 'soundAttack', 'soundSharpness', 'soundDecay', 'hardnessToTouch',
                              'odourIntensity', 'odourCharacter', 'bitterness', 'astringency', 'flavourDominance'}

def publiques(paliers):
    return sorted(paliers.get('publiable', []) + paliers.get('publiable avec exemplaires incomplets', []))

# Noms (spec §13, v2.7 ; étendu en v2.8, série 9) : le dépôt sera public ; aucun prénom ni nom d'agent, ni dans les
# sources publiées ni dans les documents internes. Les noms publics de l'équipe ne paraissent que dans les fichiers
# autorisés ci-dessous (citation, licences, §13 de la spec) et sur la page « Qui sommes-nous ? » (maquette).
import re
# La liste des noms cherchés n'est pas dans ce fichier (publié) : elle est lue dans la variable d'environnement PPP_NOMS
# (motifs séparés par « | »), dans un fichier `.noms-prives` à la racine (un motif par ligne ; ignoré par Git) et, dans le
# dépôt de travail, dans maquette/noms-prives.txt (sections [personnes] et [agents] ; jamais publié). Sans aucune source,
# le contrôle des noms n'est pas exécuté (il est fait avant chaque publication par l'équipe).
def _motifs():
    racine = os.path.normpath(os.path.join(FD, '..'))
    m = os.environ.get('PPP_NOMS', '').split('|')
    f = os.path.join(racine, '.noms-prives')
    if os.path.exists(f):
        m += [l.strip() for l in open(f, encoding='utf-8') if l.strip() and not l.startswith('#')]
    f = os.path.join(racine, 'maquette', 'noms-prives.txt')
    if os.path.exists(f):
        sec = None
        for l in open(f, encoding='utf-8').read().split('\n'):
            if not l.strip() or l.lstrip().startswith('#'): continue
            if re.match(r'^\[\w+\]$', l.strip()): sec = l.strip()[1:-1]; continue
            if sec in ('personnes', 'agents'): m.append(l.strip())
    m = sorted({x.strip() for x in m if x.strip()}, key=len, reverse=True)
    return re.compile(r'(?<![A-Za-zÀ-ÿ])(' + '|'.join(re.escape(x) for x in m) + r')(?![A-Za-zÀ-ÿ])', re.I) if m else None   # « _ », « - », « . », chiffres : séparateurs
NOMS = _motifs()
RACINE = os.path.normpath(os.path.join(FD, '..'))
# Fichiers où les noms publics sont autorisés (liste blanche).
NOMS_AUTORISES = {'CITATION.cff', 'LICENSE', 'LICENSE-CONTENT.md', 'CONTRIBUTORS.md', 'docs/comment-citer.md'}   # compte.py n'en fait plus partie : il ne contient aucun nom
NOMS_SECTION_AUTORISEE = {'PPP_Specification.md': '## 13.',            # autorisés dans cette section seulement
                          'docs/public/README-accueil.md': '## Citer'}    # forme de citation du README public
# Exceptions, non corrigées (documents historiques et domaine de la maquette) : comptées, pas signalées.
NOMS_EXCEPTIONS = (re.compile(r'^docs/crash-test-0\d[^/]*\.md$'), re.compile(r'^docs/guide-structure-ontologie\.md$'),
                   re.compile(r'^maquette/'))
NOMS_EXT = re.compile(r'(\.(md|ya?ml|cff|txt|py|html|json)|^LICENSE[^/]*)$')
NOMS_IGNORES = {'.git', 'local', '__pycache__', 'node_modules'}

def _fichiers_texte():
    for d, sous, fs in os.walk(RACINE):
        sous[:] = [s for s in sous if s not in NOMS_IGNORES]
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), RACINE).replace(os.sep, '/')
            if f.startswith('._') or not NOMS_EXT.search(f):
                continue
            yield rel

def _section(lignes, titre):
    """Indices (début, fin) de la section de niveau 2 qui commence par `titre`."""
    deb = next((i for i, l in enumerate(lignes) if l.startswith(titre)), None)
    if deb is None:
        return (0, 0)
    fin = next((i for i in range(deb + 1, len(lignes)) if lignes[i].startswith('## ')), len(lignes))
    return (deb, fin)

def noms_publics(avec_exceptions=False):
    """Liste (fichier, ligne, nom) des noms trouvés hors des fichiers et sections autorisés ;
    avec avec_exceptions, renvoie aussi le compte par fichier d'exception."""
    out, exc = [], {}
    if NOMS is None:   # aucune liste de noms disponible (dépôt public sans PPP_NOMS ni .noms-prives) : contrôle non exécuté
        return (out, exc) if avec_exceptions else out
    for rel in sorted(_fichiers_texte()):
        if rel in NOMS_AUTORISES:
            continue
        try:
            lignes = open(os.path.join(RACINE, rel), encoding='utf-8').read().split('\n')
        except (UnicodeDecodeError, OSError):
            continue
        if any(e.search(rel) for e in NOMS_EXCEPTIONS):
            n = sum(len(NOMS.findall(l)) for l in lignes)
            if n:
                exc[rel] = n
            continue
        deb, fin = _section(lignes, NOMS_SECTION_AUTORISEE[rel]) if rel in NOMS_SECTION_AUTORISEE else (0, 0)
        for n, l in enumerate(lignes, 1):
            if deb <= n - 1 < fin:
                continue
            for m in NOMS.finditer(l):
                out.append((rel, n, m.group(1)))
    return (out, exc) if avec_exceptions else out


# --- questions de compétence (spec §6 ; série 46 bis) -------------------------------------------
def cq_de_la_spec():
    """Ids des CQ, lus dans les lignes « - CQn. » de la section 6 de la spec."""
    t = open(os.path.join(os.path.dirname(FD), 'PPP_Specification.md'), encoding='utf-8').read()
    a = t.index('\n## 6. Questions de compétence')
    return set(re.findall(r'^- (CQ\d+[a-z]?)\. ', t[a:t.index('\n## 7.', a)], re.M))

def lire_cq(valeur):
    """CQ nommées par un champ cq_couvertes (« CQ4a–e » vaut CQ4a à CQ4e), et les morceaux qui n'en nomment aucune."""
    ids, reste = [], []
    for m in re.split(r'\s*,\s*', str(valeur or '').strip()):
        r = re.fullmatch(r'CQ(\d+)([a-z])?(?:[–-]([a-z]))?', m)
        if not r:
            if m:
                reste.append(m)
            continue
        n, x, y = r.groups()
        ids += ['CQ%s%s' % (n, chr(c)) for c in range(ord(x), ord(y) + 1)] if x and y else ['CQ%s%s' % (n, x or '')]
    return ids, reste

def cq_fautives(d, connues):
    """Morceaux de cq_couvertes qui ne nomment pas une CQ existante (valeur vide comprise), et CQ en double (série 46 ter)."""
    ids, reste = lire_cq(d.get('cq_couvertes'))
    fautes = reste + [c for c in ids if c not in connues] + ['%s en double' % c for c in sorted({c for c in ids if ids.count(c) > 1})]
    return fautes or ([] if ids else ['(aucune CQ nommée)'])

def ligne_statuts(fiches):
    """Statuts éditorial et épistémique des fiches actives, et fiches réservées de reserve/ (série 115 : remplace la ligne
    d'état écrite à la main le 2026-10-11, périmée)."""
    n = len(fiches)
    cpt = lambda k: ', '.join('`%s` %d' % (v, c) for v, c in sorted(__import__('collections').Counter(str(d.get(k)) for d in fiches.values()).items()))
    res = []
    for f in sorted(glob.glob(os.path.join(FD, 'reserve', '*.yaml'))):
        d = yaml.safe_load(open(f, encoding='utf-8'))
        res.append('`%s` (`%s`)' % (d['id'].replace('ppp:', ''), d.get('statut')))
    return ('- **Statuts des %d fiches actives** : statut éditorial %s ; statut épistémique %s ; fiches réservées hors liste active (`reserve/`) : %s.'
            % (n, cpt('statut'), cpt('statut_epistemique'), ', '.join(res) or '—'))

# --- tableau des conditions critiques par fiche (série 115) ---------------------------------------------------------------
X12_DEBUT, X12_FIN = '<!-- x12:debut', '<!-- x12:fin -->'
ETATS_LONGS = {'explicabilité validée': 'explicabilité validée par la relecture explicative',
               'exemple concret manquant': 'langage courant validé ; exemple concret manquant'}

def bloc_conditions(fiches, ex):
    """Toutes les fiches actives (comme le bloc des comptes), avec leur état de travail, leur palier de publication, leurs
    conditions critiques (`conditions_critiques`, et `conditions_fixees` quand la définition fixe une facette) et le nombre
    de régions illustrées par un exemplaire relu."""
    lignes = ['<!-- x12:debut (calculé par fiches/compte.py ; ne pas corriger à la main) -->',
              '| Fiche | État | Publication | Conditions critiques | Régions avec exemplaire relu |',
              '|---|---|---|---|---|']
    for i, d in sorted(fiches.items()):
        e = etat(d)
        e = ('bloquée ' + motifs_blocage([i], fiches).split('` ', 1)[1]) if e == 'bloquée' else ETATS_LONGS.get(e, e)   # « bloquée par une question à trancher »
        cc = ', '.join('`%s`' % c for c in d.get('conditions_critiques') or []) or '—'
        fx = d.get('conditions_fixees') or {}
        if fx:
            cc += ' ; fixée par la définition : ' + ', '.join('`%s` = `%s`' % kv for kv in sorted(fx.items()))
        ill, cles = regions_illustrees(d, ex, relues_seulement=True)
        lignes.append('| `%s` | %s | %s | %s | %d / %d |' % (i.replace('ppp:', ''), e, palier(d, ex)[0], cc, len(ill), len(cles)))
    lignes.append('<!-- x12:fin -->')
    return '\n'.join(lignes)

MARQ_DEBUT, MARQ_FIN = '<!-- compte:debut', '<!-- compte:fin -->'

def decouper_readme(r, MARQ_DEBUT=MARQ_DEBUT, MARQ_FIN=MARQ_FIN):
    """Repère le bloc généré par marqueurs en début de ligne (série 48 ter).
    Rend (bloc, fautes) : fautes signale un marqueur absent, en double ou hors début de ligne, et un titre « ## » en double."""
    lignes = r.split('\n')
    fautes = []
    for m in (MARQ_DEBUT, MARQ_FIN):
        n = [k for k, l in enumerate(lignes) if l.startswith(m)]
        if len(n) != 1:
            fautes.append('marqueur %s présent %d fois en début de ligne (1 attendu)' % (m, len(n)))
        for k, l in enumerate(lignes):
            if m in l and not l.startswith(m):
                fautes.append('marqueur %s hors début de ligne, l.%d' % (m, k + 1))
    titres = [l.strip() for l in lignes if l.startswith('## ')]
    for t in sorted({t for t in titres if titres.count(t) > 1}):
        fautes.append('titre « %s » présent %d fois' % (t, titres.count(t)))
    d = [k for k, l in enumerate(lignes) if l.startswith(MARQ_DEBUT)]
    f = [k for k, l in enumerate(lignes) if l.startswith(MARQ_FIN)]
    if len(d) == 1 and len(f) == 1 and d[0] < f[0]:
        return '\n'.join(lignes[d[0]:f[0] + 1]), fautes
    if len(d) == 1 and len(f) == 1:
        fautes.append('marqueur de fin avant le marqueur de début')
    return '', fautes

def ecrire_readme(texte, texte_x12):
    """Remplace les deux blocs entre leurs marqueurs ; refuse d'écrire (rien n'est écrit) si le README ou le calcul est anormal."""
    p = os.path.join(FD, 'README.md')
    r = open(p, encoding='utf-8').read()
    for t, (md, mf) in ((texte, (MARQ_DEBUT, MARQ_FIN)), (texte_x12, (X12_DEBUT, X12_FIN))):
        actuel, fautes = decouper_readme(r, md, mf)
        if fautes or not actuel or not t.startswith(md) or not t.rstrip().endswith(mf):
            print('fiches/README.md : réécriture refusée (%s)' % ('; '.join(fautes) or 'bloc calculé vide ou sans marqueurs'))
            sys.exit(1)
        r = r.replace(actuel, t.rstrip('\n'), 1)
    open(p, 'w', encoding='utf-8').write(r)
    print('fiches/README.md : bloc de comptes et tableau des conditions critiques réécrits.')

if __name__ == '__main__':
    texte, fiches, ex = bloc()
    texte_x12 = bloc_conditions(fiches, ex)
    if '--verifier' in sys.argv:
        r = open(os.path.join(FD, 'README.md'), encoding='utf-8').read()
        actuel, fautes = decouper_readme(r)
        ok = not fautes
        for f in fautes:
            print('fiches/README.md : %s' % f)
        if actuel != texte:
            print('fiches/README.md : bloc de comptes périmé ; relancer fiches/compte.py --ecrire.')
            ok = False
        actuel_x12, fautes_x12 = decouper_readme(r, X12_DEBUT, X12_FIN)
        for f in fautes_x12:
            if f not in fautes:
                print('fiches/README.md : %s' % f)
            ok = False
        if actuel_x12 != texte_x12:
            print('fiches/README.md : tableau des conditions critiques périmé ; relancer fiches/compte.py --ecrire.')
            ok = False
        for i, d in sorted(fiches.items()):
            for k, rid, m in appels_manquants(d):
                print('appel [[%s]] manquant ou fautif : %s, %s : « %s »' % (rid, i, k, m))
                ok = False
        for i, d in sorted(fiches.items()):
            for rid, role in roles_hors_liste(d):
                print('rôle de référence hors liste : %s, référence %s : « %s » (rôles admis : %s ; PPP_FicheType.md, spec §9.7 P)'
                      % (i, rid, role, ', '.join(ROLES_REFERENCES)))
                ok = False
        for i, d in sorted(fiches.items()):
            for rid in references_en_double(d):
                print('référence en double : %s, id « %s » présent plusieurs fois dans references' % (i, rid))
                ok = False
        connues = cq_de_la_spec()
        for i, d in sorted(fiches.items()):
            f = cq_fautives(d, connues)
            if f:
                print('cq_couvertes fautif : %s : « %s » ne nomme pas une CQ de la spec §6 (%s)' % (i, d.get('cq_couvertes'), ', '.join(f)))
                ok = False
        calc = set()
        for i, d in fiches.items():
            if palier(d, ex)[0] != 'pas publiable':
                calc.add(i.replace('ppp:', ''))
        if calc != FICHES_PUBLIQUES_ATTENDUES:
            print('fiches publiques : écart avec la liste attendue (%d attendues) : en plus %s ; en moins %s'
                  % (len(FICHES_PUBLIQUES_ATTENDUES), sorted(calc - FICHES_PUBLIQUES_ATTENDUES) or '—', sorted(FICHES_PUBLIQUES_ATTENDUES - calc) or '—'))
            ok = False
        for f, n, nom in noms_publics():
            print('nom hors des fichiers autorisés : %s:%d : %s' % (f, n, nom))
            ok = False
        for f in verifier_sens():
            print(f)
            ok = False
        for i, d in sorted(fiches.items()):
            for msg in controle_mesure(i, d):
                print('mesure (non bloquant) : %s : %s' % (i, msg))
        if not ok:
            sys.exit(1)
        print('fiches/README.md : comptes à jour ; tableau des conditions critiques à jour ; appels [[id]] complets ; cq_couvertes valides ; rôles de références dans la liste fermée ; aucune référence en double ; %d fiches publiques, comme attendu ; aucun nom hors des fichiers autorisés ; exemplaires du toucher, de l’ouïe et de l’odorat comptés selon la spec.' % len(FICHES_PUBLIQUES_ATTENDUES))
    elif '--ecrire' in sys.argv:
        ecrire_readme(texte, texte_x12)
    elif '--noms' in sys.argv:
        r, exc = noms_publics(avec_exceptions=True)
        for f, n, nom in r:
            print('%s:%d : %s' % (f, n, nom))
        for f, n in sorted(exc.items()):
            print('exception (non corrigée) : %s : %d' % (f, n))
        print('noms hors des fichiers autorisés : %d (fichiers autorisés : %s ; spec : §13 seulement)'
              % (len(r), ', '.join(sorted(NOMS_AUTORISES))))
        sys.exit(1 if r else 0)
    elif '--paliers' in sys.argv:
        for i, d in sorted(fiches.items()):
            p, r, mention = palier(d, ex)
            r = r + (['mesure : à renseigner'] if d.get('mesure') is None else [])   # série 53 bis : non bloquant
            print('%-28s %-40s %s' % (i, p, ' ; '.join(r + (['mention : « %s »' % mention] if mention else []))))
    else:
        print(texte)
        print()
        print(texte_x12)
