# Biathlon VMA - APK Tablette (WebView)

Variante optimisée tablette:
- Orientation verrouillée en paysage
- Plein écran immersif (barres système masquées)
- Écran toujours allumé

## Build APK (Android Studio)
1) Ouvrir le dossier dans Android Studio
2) Attendre la synchro Gradle
3) Build > Build APK(s)

APK: app/build/outputs/apk/


## Générer une version Release signée (recommandé)

### A) Créer un keystore (une seule fois)
Dans Android Studio :
**Build > Generate Signed Bundle / APK...** puis **APK** > **Create new...**

Garde précieusement le fichier `.jks` et les mots de passe.

### B) Ajouter `keystore.properties`
À la racine du projet (au même niveau que `settings.gradle.kts`) crée un fichier : `keystore.properties`

Contenu (exemple) :
storeFile=/chemin/vers/biathlonvma.jks
storePassword=TON_MDP
keyAlias=biathlonvma
keyPassword=TON_MDP_CLE

### C) Générer l'APK Release
Dans Android Studio :
**Build > Generate Signed Bundle / APK...** > **APK** > choisir ton keystore > **Finish**

APK signé généré :
`app/build/outputs/apk/release/app-release.apk`



## Notes Mac (M1/M2/M3) / Android Studio

- Dézippe le projet **hors iCloud/Dropbox** (ex: `~/AndroidStudioProjects/biathlonvma_apk_tablette`)
- Dans Android Studio : **Settings > Build, Execution, Deployment > Gradle**
  - **Gradle JDK : Embedded JDK (17)**
- Le projet contient un **Gradle Wrapper** : au premier build, Gradle sera téléchargé (internet requis une seule fois).
