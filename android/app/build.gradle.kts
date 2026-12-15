import java.util.Properties
import java.io.FileInputStream

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.biathlonvma.app"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.biathlonvma.app"
        minSdk = 23
        targetSdk = 34
        versionCode = 18
        versionName = "1.17-tablette"
    }

    
// --- Signing (Release) ---
// Crée un fichier keystore.properties à la racine du projet (à côté de settings.gradle.kts) :
// storeFile=/chemin/vers/ton_keystore.jks
// storePassword=...
// keyAlias=...
// keyPassword=...

    val keystorePropsFile = rootProject.file("keystore.properties")
    val hasKeystore = keystorePropsFile.exists()

    val keystoreProps = Properties().apply {
        if (hasKeystore) load(keystorePropsFile.inputStream())
    }

signingConfigs {
    create("release") {
        if (hasKeystore) {
            storeFile = file(keystoreProps["storeFile"] .toString())
            storePassword = keystoreProps["storePassword"] .toString()
            keyAlias = keystoreProps["keyAlias"] .toString()
            keyPassword = keystoreProps["keyPassword"] .toString()
        }
    }
}

buildTypes {

        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("release")
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.webkit:webkit:1.11.0")
}
