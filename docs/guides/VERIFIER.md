# Vérifier un téléchargement

Nyaox est distribué **uniquement** depuis son site officiel et la page des versions de son dépôt GitHub officiel `Nyaox/nyaox.github.io`. Une copie trouvée ailleurs peut avoir été modifiée : ne l'installez pas.

Chaque version publie une **empreinte SHA-256** (sur la page Télécharger, dans les notes de version et dans le fichier `SHA256SUMS.txt`). Si l'empreinte de votre fichier est différente, même d'un seul caractère, **n'installez pas** le fichier et signalez-le-nous.

## Sous Windows

1. Ouvrez le dossier **Téléchargements**.
2. Clic droit dans le dossier, **Ouvrir dans le Terminal** (ou lancez **PowerShell**).
3. Tapez, en adaptant le nom du fichier :

```
Get-FileHash .\Nyaox-Desktop-Setup-0.2.1.exe -Algorithm SHA256
```

4. Comparez la valeur affichée (colonne *Hash*) avec celle du site. Majuscules et minuscules n'ont pas d'importance.

## Pour un fichier APK (Android TV, tablette)

- **Le plus simple** : téléchargez l'APK sur un ordinateur, vérifiez-le comme ci-dessus (`Get-FileHash` sous Windows, `shasum -a 256 fichier.apk` sous macOS, `sha256sum fichier.apk` sous Linux), puis transférez-le sur votre appareil.
- **Sur l'appareil** : une application de calcul d'empreinte (« hash checker ») peut afficher le SHA-256 d'un fichier. Choisissez-en une réputée et sans autorisation inutile.

## Empreinte du certificat Android

Toutes les versions Android de Nyaox sont signées avec **le même certificat**. Android refuse d'installer une mise à jour signée par un autre certificat : si votre appareil indique un conflit de signature lors d'une mise à jour, **n'insistez pas** et ne désinstallez pas Nyaox pour forcer l'installation ; signalez-le-nous.

Les utilisateurs avancés peuvent vérifier le certificat avec `apksigner verify --print-certs Nyaox-Android-0.7.2.apk` (outil des Android SDK Build-Tools) et comparer l'empreinte SHA-256 du certificat à celle publiée dans les notes de version.

## Et l'antivirus ?

Une analyse antivirus sans alerte est un bon signe, pas une garantie. Une alerte de menace, elle, est un vrai signal d'arrêt : n'installez pas le fichier et signalez-le-nous en indiquant le nom de la menace. Nous ne vous demanderons jamais de désactiver Microsoft Defender, SmartScreen, le pare-feu Windows ou Google Play Protect.
