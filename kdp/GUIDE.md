# Guide : du prompt au livre en vente sur Amazon

> **Le livre est prêt.** Les deux fichiers à envoyer sur Amazon KDP sont dans
> `a_envoyer_sur_amazon/` : `interieur.pdf` et `couverture.pdf`. Allez directement à
> l'étape 5. Avant de publier, remplacez « Votre nom d'auteur » dans `livre.json`, puis
> relancez `python3 fabriquer_cahier.py`.
>
> Les 50 dessins et l'illustration de couverture sont dessinés par programme, avec les
> fichiers du dossier `dessins/` : `python3 dessins/generer.py` refait les 50 dessins et
> `python3 dessins/couverture.py` refait l'illustration. Ce sont des images créées par
> une IA (Claude) : à l'étape 5, répondez **OUI** à la question sur le contenu généré par IA.

Ce dossier fabrique automatiquement les **deux fichiers PDF** demandés par Amazon KDP
pour un cahier de coloriage broché :

| Fichier | Contenu |
|---|---|
| `sortie/interieur.pdf` | Les 108 pages du livre, au format 8,5 × 11 pouces (21,6 × 27,9 cm) |
| `sortie/couverture.pdf` | La couverture complète : dos, tranche et devant, avec fond perdu |

## Ce que contient le livre

1. Page de titre (le titre est en lettres creuses, à colorier aussi)
2. Mentions légales (© et droits réservés)
3. « Ce livre appartient à… »
4. Petits conseils
5. « Teste tes couleurs » (24 formes pour essayer ses feutres)
6. Les **50 dessins**, chacun sur une page de droite, avec le nom de l'animal en
   lettres creuses. **Le dos de chaque dessin reste blanc** pour que les feutres ne
   traversent pas.
7. Un diplôme du super coloriste
8. Une page « Merci » qui invite les parents à laisser un avis sur Amazon

## Étape 1 : créer les 50 dessins

1. Utilisez les prompts du fichier `../prompts/coloriage-bebes-animaux-50-prompts.md`.
2. Pour chaque animal, générez 4 versions et gardez la plus propre :
   - les traits sont bien fermés, il n'y a ni gris ni ombres ;
   - les pattes sont correctes et il n'y a pas de doigts en trop ;
   - il n'y a pas de texte parasite dans l'image.
3. Enregistrez chaque image sous le **numéro du prompt**, au format PNG ou JPG :
   `01.png` (lion), `02.png` (éléphant), …, `50.png` (dragon).
4. Placez-les dans le dossier `kdp/images/`.

**Résolution :** visez au moins 1500 pixels de haut. Si une image est trop petite,
le programme vous le signale. Agrandissez-la alors avec **Upscayl**, un logiciel
gratuit.

**Pas besoin de nettoyer les images :** le programme les passe automatiquement en
noir et blanc pur, retire les marges blanches, les met à la bonne taille et lisse
les traits en 300 DPI.

## Étape 2 : l'illustration de couverture (conseillée)

Générez une illustration **en couleur** avec ce prompt :

```
Cute baby animals together in a sunny flower meadow: a lion cub, a panda, a bunny,
a baby elephant and a kitten, kawaii cartoon style, bright cheerful colors, soft
shapes, children's book illustration, no text --ar 4:3 --v 7
```

Enregistrez-la sous `kdp/images/couverture.png`. Sans elle, le premier dessin sert
d'illustration de couverture.

## Étape 3 : personnaliser `livre.json`

Ouvrez `livre.json` avec un éditeur de texte et modifiez au minimum ces champs :

- `"auteur"` : votre nom ou un nom de plume ;
- `"titre"`, `"sous_titre"`, `"accroche"` : les textes de la couverture ;
- `"texte_quatrieme"` : le texte du dos du livre ;
- `"couleur_principale"` et `"couleur_secondaire"` : les couleurs de la couverture ;
- `"papier"` : `"blanc"` (conseillé pour le coloriage) ou `"creme"`. Ce choix doit être
  **le même que sur KDP**, car il change l'épaisseur de la tranche.

Gardez les guillemets et les virgules en place, sinon le fichier ne sera plus lisible.

## Étape 4 : fabriquer les PDF

Il faut Python 3. Une seule fois, installez les deux outils nécessaires :

```
pip install pillow reportlab
```

Ensuite, depuis le dossier `kdp` :

```
python3 fabriquer_cahier.py
```

Pour faire un essai avant d'avoir les 50 images :

```
python3 fabriquer_cahier.py --brouillon
```

Ouvrez ensuite `sortie/apercu_couverture.png` :

- les **lignes rouges** montrent où le papier sera coupé et où se trouve la tranche ;
- le **cadre bleu** montre la zone où Amazon imprimera le code-barres. Elle doit
  rester vide.

## Étape 5 : publier sur Amazon KDP (kdp.amazon.com)

**Détails du livre**
- Langue : français. Remplissez le titre, le sous-titre et l'auteur.
- Description : reprenez le texte du dos du livre.
- **Mots-clés** (7 cases), par exemple :
  - coloriage enfant 3 ans
  - cahier de coloriage animaux
  - coloriage maternelle
  - livre coloriage 4 5 6 ans
  - coloriage animaux mignons kawaii
  - cadeau enfant 3 ans
  - premier cahier de coloriage
- **Catégories** :
  - Livres pour enfants › Activités, jeux et loisirs créatifs › Coloriage
  - Livres pour enfants › Animaux
- Contenu à caractère sexuel : non. Âge de lecture : de 3 à 6 ans.

**Contenu**
- Impression : **noir et blanc**, papier **blanc** (le même que dans `livre.json`).
- Format : **21,59 × 27,94 cm (8,5 × 11 po)**.
- Fond perdu : **pas de fond perdu**.
- Finition de la couverture : **mate** (plus agréable pour un livre d'enfant).
- Manuscrit : envoyez `sortie/interieur.pdf`.
- Couverture : choisissez « Télécharger une couverture déjà prête » et envoyez
  `sortie/couverture.pdf`.
- **Contenu généré par IA : répondez OUI**, pour les images. Amazon l'exige.
- Cliquez sur **« Lancer l'aperçu »** et parcourez tout le livre avant de valider.

**Prix**
- Pour 108 pages en noir et blanc, un prix de **6,99 € à 7,99 €** est courant.
  KDP affiche votre redevance pour chaque prix.
- Avant de vendre, commandez un **exemplaire d'auteur** pour vérifier le livre imprimé.

## En cas de problème

| Message | Solution |
|---|---|
| « Images manquantes » | Vérifiez les noms des fichiers : `01.png` à `50.png`, dans `kdp/images/`. |
| « image trop petite » | Agrandissez l'image ×2 ou ×4 avec Upscayl. |
| « beaucoup de gris » | Regénérez l'image, ou baissez `seuil_noir_et_blanc` (par exemple à 140). |
| Traits trop fins ou cassés | Montez `seuil_noir_et_blanc` (par exemple à 200). |
| KDP refuse la couverture | Vérifiez que le papier choisi sur KDP est le même que dans `livre.json`. |

La police Fredoka est libre (licence SIL OFL, voir `fonts/OFL.txt`). Elle peut être
utilisée dans un livre vendu.
