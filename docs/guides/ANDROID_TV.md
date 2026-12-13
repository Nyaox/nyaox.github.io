# Installer Nyaox sur Android TV et Google TV

**Version Alpha** — gratuite pendant la phase de test. Testée sur un téléviseur TCL Google TV
(Android 12). Les autres modèles Android TV / Google TV récents devraient fonctionner ; signalez-nous
tout problème. Configuration requise : Android 7.0 ou plus récent (minimum technique ; testé sur Android 12 et 14).

## Android TV ou Google TV ?
Les deux sont des téléviseurs Android. **Google TV** est l'interface plus récente (TCL, Sony,
Chromecast avec Google TV…). L'installation est la même ; seuls les noms des menus changent un peu.

## 1. Préparer le téléviseur
Nyaox n'est pas (encore) sur le Google Play Store : il s'installe depuis un fichier **APK**.
1. Installez depuis le Play Store une application qui sait télécharger un fichier, par exemple
   **Downloader** (d'AFTVnews) ou un gestionnaire de fichiers.
2. Autorisez **cette application uniquement** à installer des applications :
   - Google TV : **Paramètres › Système › À propos** : appuyez 7 fois sur **Version de l'OS
     Android TV** si l'option suivante n'apparaît pas, puis **Paramètres › Applications ›
     Sécurité et restrictions › Sources inconnues** → activez l'application choisie.
   - Android TV : **Paramètres › Sécurité et restrictions › Sources inconnues** → activez
     l'application choisie.
3. Ne désactivez pas **Google Play Protect**.

## 2. Télécharger et installer
1. Dans Downloader, saisissez l'adresse de la page **Téléchargements** du site Nyaox et
   choisissez **Android TV / Google TV**.
2. À la fin du téléchargement, choisissez **Installer**. Si Play Protect affiche un message pour
   une application inconnue, lisez-le : vous pouvez installer si le fichier vient bien du site
   officiel (empreinte SHA-256 identique), sinon annulez.
3. Ouvrez **Nyaox** depuis la liste des applications.

## 3. Première configuration
- Télécommande : flèches pour se déplacer, OK pour valider, **Retour deux fois** pour ouvrir la
  barre de navigation Nyaox.
- **Paramètres › Sources IPTV** pour ajouter une source Xtream Codes ou M3U, ou **Nyaox
  Connect** pour l'envoyer depuis une tablette ou un ordinateur (bien plus simple qu'au clavier
  de la télécommande) : la télévision affiche un code à 6 chiffres et un QR code.
- Les identifiants sont chiffrés sur le téléviseur et ne sont envoyés qu'à votre fournisseur.

## 4. Mettre à jour
Téléchargez la nouvelle version et installez-la par-dessus : vos sources, favoris et paramètres
sont conservés.

## 5. Désinstaller
**Paramètres › Applications › Nyaox › Désinstaller.** Sur Android, la désinstallation efface
aussi les données de Nyaox (sources, favoris).
