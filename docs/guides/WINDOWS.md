# Installer Nyaox sur Windows

**Version Alpha** — gratuite pendant la phase de test, des défauts peuvent subsister.
Configuration requise : Windows 10 ou 11, 64 bits (x64). Aucun compte, aucune publicité.

## 1. Télécharger
1. Ouvrez la page **Téléchargements** du site officiel Nyaox.
2. Dans la carte **Windows**, cliquez sur **Télécharger pour Windows**. Le fichier s'appelle
   `Nyaox-Desktop-Setup-<version>.exe`.
3. Ne téléchargez Nyaox que depuis le site officiel ou sa page de versions officielle.

## 2. Vérifier le fichier (recommandé)
Chaque version affiche une **empreinte SHA-256** : une suite de 64 caractères qui identifie le
fichier exact. Pour la comparer :
1. Ouvrez le menu Démarrer, tapez **PowerShell**, ouvrez-le.
2. Tapez (en adaptant le nom) : `Get-FileHash "$env:USERPROFILE\Downloads\Nyaox-Desktop-Setup-0.2.1.exe"`
3. Comparez la valeur affichée avec celle du site. **Si elles diffèrent, n'installez pas** et
   signalez-le-nous.

Vous pouvez aussi faire analyser le fichier par Microsoft Defender : clic droit sur le fichier →
**Analyser avec Microsoft Defender**.

## 3. Installer
1. Double-cliquez sur le fichier téléchargé.
2. Windows peut afficher **« Windows a protégé votre ordinateur »** : c'est un avertissement de
   réputation, expliqué dans la page [Avertissements de Windows](AVERTISSEMENTS_WINDOWS.md).
   Après avoir vérifié l'origine et l'empreinte, cliquez sur **Informations complémentaires**, puis
   **Exécuter quand même**.
3. Cliquez sur **Installer Nyaox** (ou **Personnaliser l'installation** pour choisir le dossier et
   les raccourcis). Aucun droit administrateur n'est demandé.
4. Quand **« Nyaox est prêt. »** s'affiche, cliquez sur **Lancer Nyaox**.

## 4. Première configuration
1. Sans source, Nyaox affiche un **contenu de démonstration**.
2. Ouvrez **Paramètres › Sources IPTV › Ajouter une source** et choisissez :
   - **Xtream Codes** : adresse du serveur, nom d'utilisateur, mot de passe (fournis par votre
     fournisseur) ;
   - **Playlist M3U** : adresse de la playlist (et, si vous l'avez, celle du guide des programmes).
3. Vos identifiants sont chiffrés par Windows sur votre ordinateur ; ils ne sont envoyés qu'à votre
   fournisseur. Une adresse en `http://` (non chiffrée) est signalée par un avertissement.
4. Choisissez votre **ambiance** dans Paramètres › Ambiance (manuelle ou automatique selon l'heure
   et la météo de la ville que vous choisissez).

Nyaox ne fournit aucune chaîne ni aucun abonnement : vous devez disposer des droits nécessaires
pour les contenus de vos sources.

## 5. Utilisation
Souris : survolez et cliquez ; le symbole Nyaox en bas à gauche ouvre la barre de navigation.
Clavier : voir la page [Raccourcis clavier](RACCOURCIS.md)
(F11 plein écran, Espace lecture/pause, Ctrl + ↑/↓ volume, Échap retour…).

## 6. Mettre à jour
Téléchargez la nouvelle version et lancez son installateur : il remplace l'ancienne version
automatiquement. Vos sources, favoris, historique et paramètres sont conservés. Ne désinstallez
pas l'ancienne version avant.

## 7. Désinstaller
**Paramètres Windows › Applications › Applications installées › Nyaox › Désinstaller.**
Vos données personnelles (sources, favoris, paramètres) restent dans `%APPDATA%\Nyaox` pour une
réinstallation éventuelle ; supprimez ce dossier si vous voulez tout effacer.
