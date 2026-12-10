# LOST82 TV

App IPTV per Android, Fire TV e TV box (Xtream Codes e playlist M3U), con player ExoPlayer e VLC.

## Sicurezza
- Credenziali, preferiti, PIN e impostazioni cifrati con AES-256-GCM (chiave nel Keystore di Android, non estraibile)
- PIN di accesso con blocco progressivo dopo 5 errori; richiesto di nuovo quando si torna nell'app
- Nessuna pubblicità, nessun tracciamento, nessun servizio esterno (solo il provider; YouTube solo premendo "Trailer")
- Nessun backup cloud dei dati; certificati https accettati solo se di sistema
- Avviso quando il provider usa http (non cifrato)
- Aggiornamenti verificati: impronta SHA-256 + stessa firma dell'app installata

## Come escono gli aggiornamenti
1. Si aumentano `versionCode` e `versionName` in `app/build.gradle.kts`
2. Al push su `main`, GitHub Actions compila, firma e pubblica la release `v<versione>` con `LOST82TV.apk` e `update.json`
3. Le app installate leggono `releases/latest/download/update.json` e propongono l'aggiornamento

Servono due segreti del repository (Settings > Secrets and variables > Actions):
`KEYSTORE_BASE64` e `KEYSTORE_PASSWORD`. La chiave di firma non va MAI caricata nel repository.

## Compilare in locale
Android SDK 36, JDK 17+, `rsvg-convert`. Poi: `sh art/make-icons.sh && gradle assembleRelease`
(con `signing.properties` per la firma).
