# Organisation de GitHub Discussions

Catégories à créer **à la main** (Settings › General › Features › Discussions, puis onglet Discussions › ✏️ Categories). Supprimer les catégories proposées par défaut qui ne figurent pas ici.

| Catégorie | Format GitHub | Qui publie | Usage |
| --- | --- | --- | --- |
| 📣 Annonces | Announcement | Mainteneur uniquement | Nouvelles versions, retraits, alertes de sécurité |
| 💬 Général | Open-ended discussion | Tous | Échanges sur Nyaox |
| 💡 Suggestions | Ideas (votes) | Tous | Idées de fonctionnalités |
| 📺 Compatibilité des appareils | Open-ended discussion (modèle `compatibilite`) | Tous | « Fonctionne / ne fonctionne pas sur… » |
| 🙋 Assistance communautaire | Question & Answer | Tous | Entraide, réponse marquée |
| 🧪 Retours des testeurs | Open-ended discussion (modèle `retours-testeurs`) | Tous | Comptes rendus de tests Alpha |

Les modèles sont dans `.github/DISCUSSION_TEMPLATE/` : leur nom de fichier doit correspondre au **slug** de la catégorie (`compatibilite-des-appareils.yml`, `retours-des-testeurs.yml`). Si GitHub attribue un autre slug, renommer le fichier en conséquence.

Règles : [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Une question posée en Issue est convertie en Discussion ; un bug confirmé en Discussion est converti en Issue.
