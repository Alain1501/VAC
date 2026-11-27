# Vaccinations possibles selon le calendrier vaccinal 2026

Outil HTML autonome, sans serveur. Un seul fichier, `index.html`.

## Contenu du dépôt
- `index.html` : l'outil.
- `mentions.html` : conditions d'usage.
- `outils/mettre_a_jour_base.py` : régénère la base de vaccins (noms, présentations, prix, taux) à partir des fichiers BDPM.
- `.nojekyll` : évite le traitement Jekyll de GitHub Pages.

## Mise en ligne sur GitHub Pages, pas à pas
1. Créer un compte sur github.com puis un nouveau dépôt (bouton « New »). Choisir un nom sans accent, par exemple `vaccins-2026`.
2. Choisir la visibilité. Public, tout le monde peut voir l'outil. Un site Pages à accès privé demande une offre payante (Enterprise Cloud).
3. Déposer les fichiers : « Add file », « Upload files », glisser `index.html`, `mentions.html`, `.nojekyll` et le dossier `outils`, puis valider (« Commit changes »).
4. Ouvrir « Settings », puis « Pages ». Sous « Build and deployment », choisir « Deploy from a branch », la branche `main` et le dossier `/ (root)`, puis « Save ».
5. Après une à deux minutes, l'adresse apparaît en haut de la page Pages : `https://VOTRE-COMPTE.github.io/vaccins-2026/`.
6. Tester avec un patient fictif. Vérifier l'ordonnance, l'impression et le calcul des coûts.

## Si l'accès doit être restreint
- Cloudflare Pages avec Cloudflare Access : connexion par adresse de messagerie autorisée, gratuit jusqu'à un petit nombre d'utilisateurs.
- Serveur d'intranet de l'établissement : copier `index.html` sur le serveur web interne, après accord de la DSI.
- Simple fichier local : ouvrir `index.html` dans le navigateur, sans hébergement.

## Mise à jour des prix et des présentations
1. Télécharger sur base-donnees-publique.medicaments.gouv.fr, rubrique « Téléchargement », les trois fichiers `CIS_bdpm.txt`, `CIS_COMPO_bdpm.txt` et `CIS_CIP_bdpm.txt`.
2. Lancer : `python3 outils/mettre_a_jour_base.py CIS_bdpm.txt CIS_COMPO_bdpm.txt CIS_CIP_bdpm.txt index.html`
3. Contrôler que l'outil s'ouvre, puis déposer le nouveau `index.html` sur GitHub.
4. Mettre à jour la date de la source dans l'outil si besoin (texte « fichiers fournis le … »). Les correspondances entre vaccins et produits sont faites par numéro CIS dans l'outil. Vérifier qu'un produit retiré du marché n'est pas encore proposé.

## IA de lecture de photo
- IA dans le navigateur (réglage par défaut) : aucune installation. Au premier usage, le navigateur télécharge le moteur (jsDelivr) et le modèle SmolVLM (Hugging Face), environ 1 Go pour le modèle 500M, puis les conserve. L'image ne quitte pas l'ordinateur. Chrome ou Edge récents conseillés (WebGPU). Qualité limitée sur le manuscrit, toutes les lignes sont proposées décochées.
- IA locale (Ollama, LM Studio) : l'adresse de la page doit être autorisée côté serveur. Pour Ollama, définir `OLLAMA_ORIGINS` avec l'adresse du site, par exemple `https://VOTRE-COMPTE.github.io`.
- IA cloud : chaque utilisateur saisit sa propre clé d'API. Ne jamais écrire de clé dans `index.html` ni dans le dépôt.

## Avant diffusion à d'autres professionnels
- Faire valider la diffusion par la direction, le DPO et, si besoin, le service juridique. Un outil d'aide à la décision diffusé à des tiers peut relever du statut de dispositif médical logiciel (règlement UE 2017/745).
- Vérifier les conditions de réutilisation des fichiers BDPM et conserver la mention de la source.
