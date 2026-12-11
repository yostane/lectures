# Initiation au développement IoT

Voici les éléments que l'on va utiliser :

- **Capteurs et actionneurs** : on va utiliser une carte de développement munie de WiFi comme le ESP32-DevKitC V4.
  Celle-ci sera reliée à de capteurs et d'actionneurs.
- **Passerelle** : on va utiliser un serveur MQTT pour échanger des messages entre les capteurs et l'application.
- **Application** : on va développer une application web pour visualiser les données et envoyer des commandes.

## Brokers MQTT

MQTT suit le modèle de publication/abonnement (pub/sub) où les clients s'abonnent à des topics pour recevoir des messages et publient des messages sur des topics. Les clients peuvent êtres des capteurs, des actionneurs ou des applications.

```mermaid
graph LR
    A[Client 1] -->|pub topic1| E((Broker))
    B[Client 2] <-->|sub topic1| E
    C[Client 3] -->|pub topic2| E
    D[Client 4] -->|pub topic2| E
    D[Client 4] <-->|sub topic1| E
```

Quelques brokers cloud MQTT gratuits qui proposent d'instancier un broker sur le cloud gratuitement et d'y associer des identifiants personnels.

- [EMQX](https://www.emqx.com/en/cloud)
- [cloudamqp](https://www.cloudamqp.com/plans.html#rmq)
- [flespi](https://flespi.com/pricing)
- [shiftr.io/cloud](https://www.shiftr.io/cloud/) (ne propose plus la création de compte).

**Exercice:**

- Créer un compte gratuit sur un des brokers MQTT ci-dessus.
- Déployer une nouvelles instance de broker MQTT.
- Configurer un nouvel utilisateur et un mot de passe pour se connecter au broker.
- Tester le broker depuis le client web intégré ou depuis [mqttx](https://mqttx.app/).

## Développement d'un client MQTT Web

### Utilisation de la librairie MQTT

Nous allons créer une webapp qui se connecte au broker MQTT et qui peut envoyer un message et en recevoir sur le topic `"test"`.

- Créer une application Vanilla avec Vite : `npm create vite`
- Installer la librairie du client MQTT : `npm install mqtt`
- Ajouter un fichier `.env` qui contient l'URL de connexion. `VITE_MQTT_URL="wss://[identifiant]:[mdp]@[url_du_broker]:8884/mqtt"`
- Ajouter le contenu suivant dans le fichier `main.js` :

    ```js
    import mqtt from 'mqtt'

    const client = mqtt.connect(import.meta.env.VITE_MQTT_URL);

    client.on('connect', asyync () => {
    console.log('connected')
    await client.subscribeAsync("test");
    await client.publishAsync("presence", "Client web connecté")
    });

    client.on('message', (topic, message) => {
    console.log('received', topic, message)
    });
    ```

- Lancer le serveur de développement : `npm run dev`
- Ouvrir la console du navigateur pour voir les messages reçus. Envoyer des messages depuis le client web intégré du broker vers le topic `"test"` pour les recevoir dans l'application (vérifier la console du navigateur).

### Utilisation de la librairie chart.js

Cette librairie permet d'afficher des graphiques en temps réel.
C'est très utile pour visualiser les données des capteurs.

- Installer la librairie : `npm install chart.js`
- Ajouter un canvas dans le fichier `index.html` :

    ```html
    <canvas id="myChart" width="400" height="400"></canvas>
    ```

- Dans `main.js`, initialiser un graph de type [line chart](https://www.chartjs.org/docs/latest/charts/line.html)
- S'abonner au topic `"temperature"`. On suppose que les messages reçus sont des nombres représentant la température. Les messages sont reçus au format texte brut (pas de JSON) comme `"25.5"`.
- A chaque réception d'un message dans le topic `"temperature"`, ajouter une nouvelle donnée au graphique comme indiqué dans [la documentation officielle](https://www.chartjs.org/docs/latest/developers/updates.html).

## Programmation embarquée

On va utiliser une carte de développement ESP32 pour ce tutoriel.
Celle-ci est équipée de WiFi, de Bluetooth et de nombreux GPIO pour connecter des capteurs et des actionneurs.
Plus précisément, on va utiliser un simulateur de cette carte proposé par [wokwi.com](https://docs.wokwi.com/guides/esp32).

![ESP32-DevKitC V4](./img/esp32-devkitc-functional-overview.jpg)

- Ouvrir la page [wokwi.com/micropython](https://wokwi.com/micropython) et explorer quelques exemples de projets pour comprendre comment ça marche.
- Si on souhaite démarrer un nouveau projet, [des modèles sont disponibles ici](https://docs.wokwi.com/guides/esp32#micropython)
- [umqtt.simple](https://mpython.readthedocs.io/en/v2.2.1/library/mPython/umqtt.simple.html) est la librairie MQTT pour MicroPython.
- ⚠️ Penser à bien vérifier les pins réservés. [Cette page](https://pinouthub.com/esp32-dev-kit-v1/) propose un tableau des pins et de leurs fonctions. Vous pouvez utiliser les pins dont la colonne **Safe to Use?** indique **Yes**.

### Quelques projets

- [ESP32 + LED](https://wokwi.com/projects/421877878949366785)
- [ESP32 + DHT22](https://wokwi.com/projects/421878757422340097)
- [LED + Bouton](https://wokwi.com/projects/423777988322853889). Attention aux pins utilisées sur la carte de type raspberry pi pico qui ne sont pas forcément compatibles avec l'ESP32.
- [Ecran SSD 1306](https://wokwi.com/projects/423777577384768513).
- [Capteur PIR](https://wokwi.com/projects/483125416016496641). ([documentation technique](https://components101.com/sensors/hc-sr501-pir-sensor))
- [Contrôle d'une LED avec MQTT](https://wokwi.com/projects/421884645656923137)

### Astuce: connexion à un broker MQTT en SSL/TLS

??? "Connexion à un serveur MQTT en SSL/TLS"

    ```python
    --8<--
    iot/micropython/02-wokwi-esp32-samples/03-MQTT/main.py
    --8<--
    ```

### Travailler avec une vraie carte ESP32

- Flasher le firmware MicroPython sur la carte ESP32. Ce firmware fait deux choses : il installe un interprêteur Python intégrant la librairie MicroPython et il lance les fichiers `boot.py` et `main.py`, dans cet ordre, s'ils existent.
    - Sous Windows, installer les drivers USB pour la carte ESP32. Généralement, il s'agit du [**CP210x Universal Windows Driver** disponible ici](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) ou [via ce lien direct](https://www.silabs.com/documents/public/software/CP210x_Universal_Windows_Driver.zip).
    - Télécharger le firmware correspondant [à votre carte](https://micropython.org/download/?port=esp32). Pour la carte ESP32-VROOM, [la page de firmware is ici](https://micropython.org/download/ESP32_GENERIC/)
    - Installer esptool : `pip install esptool` ou sur macOS: `brew install esptool`
    - Tester la connexion avec la carte : `esptool flash-id`
    - Réinitialiser la carte : `esptool erase-flash`
    - Flasher le firmware : `esptool write-flash 0x1000 fichier_firmware.bin`
- Nous pouvons tester de charger un premier programme (fichier nommé _main.py_) sur l'ESP32 avec `mpremote`.
    - Dans votre poste de travail, créer un fichier nommé _main.py_ contenant votre code MicroPython. Voici un exemple de code pour faire clignoter une LED connectée au pin 15 :

        ```py
        from machine import Pin
        from utime import sleep

        print("Hello, ESP32!")

        led = Pin(15, Pin.OUT)
        while True:
            led.on()
            sleep(0.5)
            led.off()
            sleep(0.5)
        ```

    - Installer [`mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html) : `pip install mpremote` ou sur macOS: `brew install mpremote`
    - Vérifier que le port série est bien connecté : `mpremote connect list`
    - Copier un fichier : `mpremote fs cp fichierlocal :destination`. En l'occurrence, pour copier le fichier _main.py_ : `mpremote fs cp main.py :main.py`
    - Lancer la commande `mpremote` pour vous mettre en mode REPL sur le port série de l'ESP32.
        - Dans ce mode, CTRL+C puis CTRL+D permet de redémarrer l'ESP32 pour exécuter le nouveau programme et afficher la sortie sur le terminal. Vous devriez ainsi voir **Hello, ESP32!** s'afficher sur le terminal après le redémarrage.
        - Pour quitter le mode d'affichage de la sortie, utiliser CTRL+X.

- Il est possible d'installer des librairies dans l'ESP32 avec [`mpremote mip`](https://docs.micropython.org/en/latest/reference/mpremote.html#mpremote-command-mip).
    - Par exemple, pour installer la librairie de l'écran `ssd1306` : `mpremote mip install ssd1306`
- Certains IDE comme [Thonny](https://thonny.org/) proposent un suuport des commandes `esptool` et `mpremote` pour interagir avec l'ESP32 directement depuis l'IDE.
    - [Ce guide montre comment utiliser MicroPython + ESP32 avec Thonny](https://randomnerdtutorials.com/getting-started-thonny-micropython-python-ide-esp32-esp8266/)

## Cartes de développement alternatives

- [FKS0001 ESP32](./assets/FKS0001%20Arduino%20Tutorial.pdf). Source officielle de la [doc + exemples](https://xiazai.keyesrobot.cn/keyestudio/FKS0001.7z)

## Lexique

- GND: (Ground) la terre ou le 0V
- VCC: (Voltage Common Collector) le +5V ou +3.3V. La tension d'alimentation.
- GP: (General Purpose) broche à usage général (broche I/O)

## Sources et références

- Simulateur de carte de développement alternatif mais qui ne propose pas de ESP32 [tinkercad.com/circuits](https://www.tinkercad.com/circuits)
- [Getting started with MicroPython on the ESP32](https://docs.micropython.org/en/latest/esp32/tutorial/intro.html)
