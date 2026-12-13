# Avertissements de sécurité Windows

Windows protège votre ordinateur avec trois outils différents. Ils n'ont pas le même rôle.

| Outil | Ce qu'il fait | Ce que vous pouvez voir avec Nyaox |
|---|---|---|
| **Microsoft Defender SmartScreen** | Évalue la **réputation** d'un programme téléchargé : est-il connu, signé par un éditeur reconnu, téléchargé par beaucoup de personnes ? | « Windows a protégé votre ordinateur » au premier lancement de l'installateur. |
| **Microsoft Defender Antivirus** | **Analyse le contenu** des fichiers à la recherche de logiciels malveillants. | Normalement rien. Une alerte de menace serait un vrai signal d'arrêt. |
| **Pare-feu Windows** | Contrôle quels programmes peuvent **communiquer sur le réseau**. | Une demande d'autorisation réseau lors de l'utilisation de Nyaox Connect. |

## Pourquoi SmartScreen affiche un avertissement
Nyaox Desktop Alpha n'a **pas encore de signature Authenticode reconnue** (un certificat payant
qui identifie officiellement l'éditeur) et il est encore peu téléchargé. SmartScreen affiche donc
un avertissement de **réputation**. Cet avertissement **ne garantit pas** qu'un fichier est sain,
et son absence non plus : c'est pourquoi nous vous demandons de vérifier le fichier vous-même.

## Vérifier avant d'installer
1. **Origine** : le fichier vient du site officiel Nyaox ou de sa page de versions officielle.
2. **Empreinte SHA-256** : identique à celle affichée sur le site (voir le guide Windows).
3. **Analyse antivirus** : clic droit → **Analyser avec Microsoft Defender** → aucune menace.
Si ces trois vérifications sont bonnes, vous pouvez cliquer sur **Informations complémentaires**
puis **Exécuter quand même**.

## Si une menace est détectée
**N'installez pas Nyaox.** Supprimez le fichier et signalez-nous le problème (page
« Signaler un problème ») en indiquant le nom de la menace affiché par Windows.

## Ce que nous ne vous demanderons jamais
- Désactiver Microsoft Defender, SmartScreen ou le pare-feu Windows.
- Ajouter une exclusion à l'antivirus.

## Nyaox Connect et le pare-feu
Nyaox Connect envoie une source de votre ordinateur vers votre télévision **sur votre réseau
local**. Pour trouver la télévision, Nyaox doit communiquer sur ce réseau ; Windows peut donc
demander une autorisation. Cochez uniquement **Réseaux privés** (votre domicile) et **jamais
Réseaux publics** (gare, hôtel, café). Le transfert est chiffré et protégé par un code à usage
unique ; aucune donnée ne passe par Internet.
