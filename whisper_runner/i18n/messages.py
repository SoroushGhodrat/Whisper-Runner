"""All interface text and its translations. Add a language by adding a column here and a
line in UI_LANGS (i18n/__init__.py)."""


# Each English text and its translations, in this order. Text missing here is shown in English.
# Polish and Ukrainian put counts after a colon ("Dostępne aktualizacje: 3") so one form fits any number.
TRANSLATED = ("no", "sv", "da", "de", "es", "fr", "pl", "uk", "fa")


MESSAGES = {
    # header and file
    "Transcribe audio with OpenAI Whisper": (
        "Transkriber lyd med OpenAI Whisper", "Transkribera ljud med OpenAI Whisper",
        "Transskriber lyd med OpenAI Whisper", "Audio mit OpenAI Whisper transkribieren",
        "Transcribe audio con OpenAI Whisper", "Transcrivez de l'audio avec OpenAI Whisper",
        "Transkrybuj dźwięk za pomocą OpenAI Whisper", "Транскрибуйте аудіо за допомогою OpenAI Whisper",
        "رونویسی صدا با OpenAI Whisper"),
    "Checking…": (
        "Sjekker…", "Kontrollerar…", "Kontrollerer…", "Wird geprüft…",
        "Comprobando…", "Vérification…", "Sprawdzanie…", "Перевірка…",
        "در حال بررسی…"),
    "No file selected": (
        "Ingen fil valgt", "Ingen fil vald", "Ingen fil valgt", "Keine Datei ausgewählt",
        "Ningún archivo seleccionado", "Aucun fichier sélectionné", "Nie wybrano pliku", "Файл не вибрано",
        "هیچ فایلی انتخاب نشده"),
    "Choose a recording file, or drop one here.": (
        "Velg en opptaksfil, eller slipp en her.",
        "Välj en inspelning, eller släpp en här.",
        "Vælg en optagelse, eller slip en her.",
        "Wählen Sie eine Aufnahme oder ziehen Sie sie hierher.",
        "Elige una grabación o suéltala aquí.",
        "Choisissez un enregistrement ou déposez-le ici.",
        "Wybierz nagranie lub upuść je tutaj.",
        "Виберіть запис або перетягніть його сюди.",
        "یک فایل ضبط‌شده انتخاب کنید، یا آن را اینجا رها کنید."),
    "Choose a recording file.": (
        "Velg en opptaksfil.", "Välj en inspelning.", "Vælg en optagelse.", "Wählen Sie eine Aufnahme.",
        "Elige una grabación.", "Choisissez un enregistrement.", "Wybierz nagranie.", "Виберіть запис.",
        "یک فایل ضبط‌شده انتخاب کنید."),
    "Choose file": (
        "Velg fil", "Välj fil", "Vælg fil", "Datei wählen",
        "Elegir archivo", "Choisir un fichier", "Wybierz plik", "Вибрати файл",
        "انتخاب فایل"),
    "Drop to open this file": (
        "Slipp for å åpne denne filen", "Släpp för att öppna filen", "Slip for at åbne filen",
        "Loslassen, um die Datei zu öffnen", "Suelta para abrir este archivo",
        "Relâchez pour ouvrir ce fichier", "Upuść, aby otworzyć ten plik", "Відпустіть, щоб відкрити цей файл",
        "برای باز کردن این فایل رها کنید"),
    "Release the mouse button to choose it.": (
        "Slipp museknappen for å velge den.",
        "Släpp musknappen för att välja den.",
        "Slip museknappen for at vælge den.",
        "Lassen Sie die Maustaste los, um sie auszuwählen.",
        "Suelta el botón del ratón para elegirlo.",
        "Relâchez le bouton de la souris pour le choisir.",
        "Zwolnij przycisk myszy, aby go wybrać.",
        "Відпустіть кнопку миші, щоб вибрати його.",
        "دکمهٔ ماوس را رها کنید تا انتخاب شود."),
    "Choose an audio file": (
        "Velg en lydfil", "Välj en ljudfil", "Vælg en lydfil", "Audiodatei wählen",
        "Elige un archivo de audio", "Choisissez un fichier audio", "Wybierz plik audio", "Виберіть аудіофайл",
        "یک فایل صوتی انتخاب کنید"),
    "Audio and video": (
        "Lyd og video", "Ljud och video", "Lyd og video", "Audio und Video",
        "Audio y vídeo", "Audio et vidéo", "Audio i wideo", "Аудіо та відео",
        "صدا و ویدیو"),
    "All files": (
        "Alle filer", "Alla filer", "Alle filer", "Alle Dateien",
        "Todos los archivos", "Tous les fichiers", "Wszystkie pliki", "Усі файли",
        "همهٔ فایل‌ها"),
    "That's a folder. Choose or drop an audio file.": (
        "Det er en mappe. Velg eller slipp en lydfil.",
        "Det är en mapp. Välj eller släpp en ljudfil.",
        "Det er en mappe. Vælg eller slip en lydfil.",
        "Das ist ein Ordner. Wählen Sie eine Audiodatei oder ziehen Sie sie hierher.",
        "Eso es una carpeta. Elige o suelta un archivo de audio.",
        "C'est un dossier. Choisissez ou déposez un fichier audio.",
        "To jest folder. Wybierz lub upuść plik audio.",
        "Це папка. Виберіть або перетягніть аудіофайл.",
        "این یک پوشه است. یک فایل صوتی انتخاب یا رها کنید."),
    "File not found": (
        "Fant ikke filen", "Filen hittades inte", "Filen blev ikke fundet", "Datei nicht gefunden",
        "Archivo no encontrado", "Fichier introuvable", "Nie znaleziono pliku", "Файл не знайдено",
        "فایل پیدا نشد"),
    "Can't open this file. Files on a phone connected by USB must be copied to this PC first.": (
        "Kan ikke åpne denne filen. Filer på en telefon koblet til med USB må kopieres til denne PC-en først.",
        "Kan inte öppna filen. Filer på en telefon som är ansluten via USB måste först kopieras till den här "
        "datorn.",
        "Kan ikke åbne filen. Filer på en telefon, der er tilsluttet med USB, skal først kopieres til denne pc.",
        "Diese Datei lässt sich nicht öffnen. Dateien auf einem per USB verbundenen Telefon müssen zuerst auf "
        "diesen PC kopiert werden.",
        "No se puede abrir este archivo. Los archivos de un teléfono conectado por USB deben copiarse primero "
        "a este PC.",
        "Impossible d'ouvrir ce fichier. Les fichiers d'un téléphone connecté en USB doivent d'abord être "
        "copiés sur ce PC.",
        "Nie można otworzyć tego pliku. Pliki z telefonu podłączonego przez USB trzeba najpierw skopiować na "
        "ten komputer.",
        "Не вдається відкрити цей файл. Файли з телефона, під'єднаного через USB, спершу потрібно скопіювати "
        "на цей ПК.",
        "این فایل باز نمی‌شود. فایل‌های گوشی متصل با USB را باید اول روی این رایانه کپی کنید."),
    "File size: {size} · Duration: {length} · Type: {ext}": (
        "Filstørrelse: {size} · Varighet: {length} · Type: {ext}",
        "Filstorlek: {size} · Längd: {length} · Typ: {ext}",
        "Filstørrelse: {size} · Varighed: {length} · Type: {ext}",
        "Dateigröße: {size} · Dauer: {length} · Typ: {ext}",
        "Tamaño: {size} · Duración: {length} · Tipo: {ext}",
        "Taille : {size} · Durée : {length} · Type : {ext}",
        "Rozmiar pliku: {size} · Długość: {length} · Typ: {ext}",
        "Розмір файлу: {size} · Тривалість: {length} · Тип: {ext}",
        "حجم فایل: {size} · مدت: {length} · نوع: {ext}"),
    "reading…": (
        "leser…", "läser…", "læser…", "wird gelesen…", "leyendo…", "lecture…", "odczyt…", "читання…",
        "در حال خواندن…"),
    "unknown": (  # a duration or a version
        "ukjent", "okänd", "ukendt", "unbekannt", "desconocida", "inconnue", "nieznana", "невідома",
        "نامشخص"),

    # model
    "Model": ("Modell", "Modell", "Model", "Modell", "Modelo", "Modèle", "Model", "Модель",
        "مدل"),
    "Download": (
        "Last ned", "Ladda ner", "Hent", "Herunterladen", "Descargar", "Télécharger", "Pobierz", "Завантажити",
        "دانلود"),
    "Checking your system…": (
        "Sjekker systemet ditt…", "Kontrollerar ditt system…", "Kontrollerer dit system…",
        "System wird geprüft…", "Comprobando tu sistema…", "Analyse de votre système…",
        "Sprawdzanie systemu…", "Перевірка системи…",
        "در حال بررسی سیستم شما…"),
    "Suggested for this PC: {model}": (
        "Anbefalt for denne PC-en: {model}", "Rekommenderas för den här datorn: {model}",
        "Anbefalet til denne pc: {model}", "Empfohlen für diesen PC: {model}",
        "Recomendado para este PC: {model}", "Recommandé pour ce PC : {model}",
        "Zalecany dla tego komputera: {model}", "Рекомендовано для цього ПК: {model}",
        "پیشنهاد برای این رایانه: {model}"),
    "Selected manually · suggested for this PC: {model}": (
        "Valgt manuelt · anbefalt for denne PC-en: {model}",
        "Valt manuellt · rekommenderas för den här datorn: {model}",
        "Valgt manuelt · anbefalet til denne pc: {model}",
        "Manuell gewählt · empfohlen für diesen PC: {model}",
        "Elegido manualmente · recomendado para este PC: {model}",
        "Choisi manuellement · recommandé pour ce PC : {model}",
        "Wybrany ręcznie · zalecany dla tego komputera: {model}",
        "Вибрано вручну · рекомендовано для цього ПК: {model}",
        "انتخاب دستی · پیشنهاد برای این رایانه: {model}"),
    "Selected manually · checking your system…": (
        "Valgt manuelt · sjekker systemet ditt…", "Valt manuellt · kontrollerar ditt system…",
        "Valgt manuelt · kontrollerer dit system…", "Manuell gewählt · System wird geprüft…",
        "Elegido manualmente · comprobando tu sistema…", "Choisi manuellement · analyse de votre système…",
        "Wybrany ręcznie · sprawdzanie systemu…", "Вибрано вручну · перевірка системи…",
        "انتخاب دستی · در حال بررسی سیستم شما…"),
    "↓ Downloading {model}…": (
        "↓ Laster ned {model}…", "↓ Laddar ner {model}…", "↓ Henter {model}…",
        "↓ {model} wird heruntergeladen…", "↓ Descargando {model}…", "↓ Téléchargement de {model}…",
        "↓ Pobieranie {model}…", "↓ Завантаження {model}…",
        "↓ در حال دانلود {model}…"),
    "✓ {model} is installed and ready": (
        "✓ {model} er installert og klar", "✓ {model} är installerad och redo",
        "✓ {model} er installeret og klar", "✓ {model} ist installiert und bereit",
        "✓ {model} está instalado y listo", "✓ {model} est installé et prêt",
        "✓ {model} jest zainstalowany i gotowy", "✓ {model} встановлено й готово",
        "✓ {model} نصب شده و آماده است"),
    "{model} isn't installed yet ({size}). Click Download to install it (needs internet).": (
        "{model} er ikke installert ennå ({size}). Klikk Last ned for å installere den (krever internett).",
        "{model} är inte installerad än ({size}). Klicka på Ladda ner för att installera den (kräver internet).",
        "{model} er ikke installeret endnu ({size}). Klik på Hent for at installere den (kræver internet).",
        "{model} ist noch nicht installiert ({size}). Klicken Sie auf Herunterladen, um es zu installieren "
        "(Internet erforderlich).",
        "{model} aún no está instalado ({size}). Haz clic en Descargar para instalarlo (requiere internet).",
        "{model} n'est pas encore installé ({size}). Cliquez sur Télécharger pour l'installer (connexion "
        "Internet requise).",
        "Model {model} nie jest jeszcze zainstalowany ({size}). Kliknij Pobierz, aby go zainstalować "
        "(wymaga internetu).",
        "{model} ще не встановлено ({size}). Натисніть «Завантажити», щоб установити (потрібен інтернет).",
        "{model} هنوز نصب نشده ({size}). برای نصب روی «دانلود» کلیک کنید (به اینترنت نیاز دارد)."),
    "Model not installed": (
        "Modellen er ikke installert", "Modellen är inte installerad", "Modellen er ikke installeret",
        "Modell nicht installiert", "Modelo no instalado", "Modèle non installé",
        "Model nie jest zainstalowany", "Модель не встановлено",
        "مدل نصب نشده"),
    "The {model} model isn't installed on this computer yet ({size}).\n\n"
    "To use it, click Download under the model list. Or choose a model that's already installed.": (
        "Modellen {model} er ikke installert på denne datamaskinen ennå ({size}).\n\n"
        "For å bruke den, klikk Last ned under modellisten. Eller velg en modell som allerede er installert.",
        "Modellen {model} är inte installerad på den här datorn än ({size}).\n\n"
        "För att använda den klickar du på Ladda ner under modellistan. Eller välj en modell som redan är "
        "installerad.",
        "Modellen {model} er ikke installeret på denne computer endnu ({size}).\n\n"
        "Klik på Hent under modellisten for at bruge den. Eller vælg en model, der allerede er installeret.",
        "Das Modell {model} ist auf diesem Computer noch nicht installiert ({size}).\n\n"
        "Klicken Sie unter der Modellliste auf Herunterladen, um es zu verwenden. Oder wählen Sie ein "
        "bereits installiertes Modell.",
        "El modelo {model} aún no está instalado en este equipo ({size}).\n\n"
        "Para usarlo, haz clic en Descargar debajo de la lista de modelos. O elige un modelo que ya esté "
        "instalado.",
        "Le modèle {model} n'est pas encore installé sur cet ordinateur ({size}).\n\n"
        "Pour l'utiliser, cliquez sur Télécharger sous la liste des modèles. Ou choisissez un modèle déjà "
        "installé.",
        "Model {model} nie jest jeszcze zainstalowany na tym komputerze ({size}).\n\n"
        "Aby go użyć, kliknij Pobierz pod listą modeli. Możesz też wybrać model, który jest już "
        "zainstalowany.",
        "Модель {model} ще не встановлено на цьому комп'ютері ({size}).\n\n"
        "Щоб скористатися нею, натисніть «Завантажити» під списком моделей. Або виберіть модель, яку вже "
        "встановлено.",
        "مدل {model} هنوز روی این رایانه نصب نشده ({size}).\n\nبرای استفاده، زیر فهرست مدل‌ها روی «دانلود» "
        "کلیک کنید. یا مدلی را انتخاب کنید که از قبل نصب شده است."),
    "Not enough disk space": (
        "Ikke nok diskplass", "Inte tillräckligt med diskutrymme", "Ikke nok diskplads",
        "Nicht genügend Speicherplatz", "Espacio en disco insuficiente", "Espace disque insuffisant",
        "Za mało miejsca na dysku", "Недостатньо місця на диску",
        "فضای دیسک کافی نیست"),
    "The {model} model needs {need}, but only {free} is free on the drive where Whisper keeps its "
    "models:\n\n{folder}\n\nFree up some space or choose a smaller model.": (
        "Modellen {model} trenger {need}, men bare {free} er ledig på disken der Whisper lagrer "
        "modellene sine:\n\n{folder}\n\nFrigjør plass eller velg en mindre modell.",
        "Modellen {model} behöver {need}, men bara {free} är ledigt på disken där Whisper sparar sina "
        "modeller:\n\n{folder}\n\nFrigör utrymme eller välj en mindre modell.",
        "Modellen {model} kræver {need}, men kun {free} er ledig på drevet, hvor Whisper gemmer sine "
        "modeller:\n\n{folder}\n\nFrigør plads, eller vælg en mindre model.",
        "Das Modell {model} benötigt {need}, aber auf dem Laufwerk, auf dem Whisper seine Modelle speichert, "
        "sind nur {free} frei:\n\n{folder}\n\nGeben Sie Speicherplatz frei oder wählen Sie ein kleineres "
        "Modell.",
        "El modelo {model} necesita {need}, pero solo hay {free} libres en la unidad donde Whisper guarda "
        "sus modelos:\n\n{folder}\n\nLibera espacio o elige un modelo más pequeño.",
        "Le modèle {model} nécessite {need}, mais seulement {free} sont libres sur le disque où Whisper "
        "stocke ses modèles :\n\n{folder}\n\nLibérez de l'espace ou choisissez un modèle plus petit.",
        "Model {model} wymaga {need}, a na dysku, na którym Whisper przechowuje modele, wolne jest tylko "
        "{free}:\n\n{folder}\n\nZwolnij miejsce lub wybierz mniejszy model.",
        "Моделі {model} потрібно {need}, але на диску, де Whisper зберігає моделі, вільно лише "
        "{free}:\n\n{folder}\n\nЗвільніть місце або виберіть меншу модель.",
        "مدل {model} به {need} فضا نیاز دارد، اما فقط {free} روی درایوی که Whisper مدل‌هایش را نگه می‌دارد "
        "خالی است:\n\n{folder}\n\nکمی فضا آزاد کنید یا مدل کوچک‌تری انتخاب کنید."),
    "Couldn't find the download link. Is openai-whisper installed?": (
        "Fant ikke nedlastingslenken. Er openai-whisper installert?",
        "Hittade inte nedladdningslänken. Är openai-whisper installerat?",
        "Kunne ikke finde downloadlinket. Er openai-whisper installeret?",
        "Download-Link nicht gefunden. Ist openai-whisper installiert?",
        "No se encontró el enlace de descarga. ¿Está instalado openai-whisper?",
        "Lien de téléchargement introuvable. openai-whisper est-il installé ?",
        "Nie znaleziono linku do pobrania. Czy openai-whisper jest zainstalowany?",
        "Не вдалося знайти посилання для завантаження. Чи встановлено openai-whisper?",
        "پیوند دانلود پیدا نشد. آیا openai-whisper نصب است؟"),
    "The downloaded file is damaged (checksum mismatch). Please try again.": (
        "Den nedlastede filen er skadet (sjekksummen stemmer ikke). Prøv igjen.",
        "Den nedladdade filen är skadad (kontrollsumman stämmer inte). Försök igen.",
        "Den hentede fil er beskadiget (kontrolsummen passer ikke). Prøv igen.",
        "Die heruntergeladene Datei ist beschädigt (Prüfsumme stimmt nicht). Bitte versuchen Sie es erneut.",
        "El archivo descargado está dañado (la suma de comprobación no coincide). Inténtalo de nuevo.",
        "Le fichier téléchargé est endommagé (somme de contrôle incorrecte). Veuillez réessayer.",
        "Pobrany plik jest uszkodzony (niezgodna suma kontrolna). Spróbuj ponownie.",
        "Завантажений файл пошкоджено (контрольна сума не збігається). Спробуйте ще раз.",
        "فایل دانلودشده آسیب دیده است (checksum مطابقت ندارد). لطفاً دوباره امتحان کنید."),

    # transcription language
    "Spoken language": (
        "Talespråk", "Talat språk", "Talesprog", "Gesprochene Sprache", "Idioma hablado", "Langue parlée",
        "Język nagrania", "Мова запису",
        "زبان گفتار"),
    "Auto detects from the first 30 seconds": (
        "Auto gjenkjenner språket fra de første 30 sekundene",
        "Auto känner igen språket från de första 30 sekunderna",
        "Auto genkender sproget ud fra de første 30 sekunder",
        "Auto erkennt die Sprache anhand der ersten 30 Sekunden",
        "Auto lo detecta en los primeros 30 segundos",
        "Auto la détecte dans les 30 premières secondes",
        "Auto rozpoznaje język z pierwszych 30 sekund",
        "Авто визначає мову за першими 30 секундами",
        "حالت خودکار زبان را از ۳۰ ثانیهٔ اول تشخیص می‌دهد"),
    "Auto": ("Auto", "Auto", "Auto", "Auto", "Auto", "Auto", "Auto", "Авто",
        "خودکار"),
    "English": (
        "Engelsk", "Engelska", "Engelsk", "Englisch", "Inglés", "Anglais", "Angielski", "Англійська",
        "انگلیسی"),
    "Norwegian": (
        "Norsk", "Norska", "Norsk", "Norwegisch", "Noruego", "Norvégien", "Norweski", "Норвезька",
        "نروژی"),
    "Swedish": ("Svensk", "Svenska", "Svensk", "Schwedisch", "Sueco", "Suédois", "Szwedzki", "Шведська",
        "سوئدی"),
    "Danish": ("Dansk", "Danska", "Dansk", "Dänisch", "Danés", "Danois", "Duński", "Данська",
        "دانمارکی"),
    "German": ("Tysk", "Tyska", "Tysk", "Deutsch", "Alemán", "Allemand", "Niemiecki", "Німецька",
        "آلمانی"),
    "More ▾": ("Flere ▾", "Fler ▾", "Flere ▾", "Mehr ▾", "Más ▾", "Plus ▾", "Więcej ▾", "Більше ▾",
        "بیشتر ▾"),
    "Arabic": ("Arabisk", "Arabiska", "Arabisk", "Arabisch", "Árabe", "Arabe", "Arabski", "Арабська",
        "عربی"),
    "Chinese": ("Kinesisk", "Kinesiska", "Kinesisk", "Chinesisch", "Chino", "Chinois", "Chiński", "Китайська",
        "چینی"),
    "Dutch": (
        "Nederlandsk", "Nederländska", "Nederlandsk", "Niederländisch", "Neerlandés", "Néerlandais",
        "Niderlandzki", "Нідерландська",
        "هلندی"),
    "Finnish": ("Finsk", "Finska", "Finsk", "Finnisch", "Finés", "Finnois", "Fiński", "Фінська",
        "فنلاندی"),
    "French": ("Fransk", "Franska", "Fransk", "Französisch", "Francés", "Français", "Francuski", "Французька",
        "فرانسوی"),
    "Hindi": ("Hindi", "Hindi", "Hindi", "Hindi", "Hindi", "Hindi", "Hindi", "Гінді",
        "هندی"),
    "Italian": (
        "Italiensk", "Italienska", "Italiensk", "Italienisch", "Italiano", "Italien", "Włoski", "Італійська",
        "ایتالیایی"),
    "Japanese": ("Japansk", "Japanska", "Japansk", "Japanisch", "Japonés", "Japonais", "Japoński", "Японська",
        "ژاپنی"),
    "Korean": ("Koreansk", "Koreanska", "Koreansk", "Koreanisch", "Coreano", "Coréen", "Koreański", "Корейська",
        "کره‌ای"),
    "Persian": ("Persisk", "Persiska", "Persisk", "Persisch", "Persa", "Persan", "Perski", "Перська",
        "فارسی"),
    "Polish": ("Polsk", "Polska", "Polsk", "Polnisch", "Polaco", "Polonais", "Polski", "Польська",
        "لهستانی"),
    "Portuguese": (
        "Portugisisk", "Portugisiska", "Portugisisk", "Portugiesisch", "Portugués", "Portugais", "Portugalski",
        "Португальська",
        "پرتغالی"),
    "Russian": ("Russisk", "Ryska", "Russisk", "Russisch", "Ruso", "Russe", "Rosyjski", "Російська",
        "روسی"),
    "Spanish": ("Spansk", "Spanska", "Spansk", "Spanisch", "Español", "Espagnol", "Hiszpański", "Іспанська",
        "اسپانیایی"),
    "Turkish": ("Tyrkisk", "Turkiska", "Tyrkisk", "Türkisch", "Turco", "Turc", "Turecki", "Турецька",
        "ترکی"),
    "Ukrainian": (
        "Ukrainsk", "Ukrainska", "Ukrainsk", "Ukrainisch", "Ucraniano", "Ukrainien", "Ukraiński", "Українська",
        "اوکراینی"),

    # actions and progress
    "Start transcribing": (
        "Start transkribering", "Starta transkribering", "Start transskribering", "Transkription starten",
        "Empezar a transcribir", "Lancer la transcription", "Rozpocznij transkrypcję", "Почати транскрибування",
        "شروع رونویسی"),
    "Pause": ("Pause", "Pausa", "Pause", "Pause", "Pausar", "Pause", "Wstrzymaj", "Пауза",
        "توقف موقت"),
    "Resume": ("Fortsett", "Fortsätt", "Fortsæt", "Fortsetzen", "Reanudar", "Reprendre", "Wznów", "Продовжити",
        "ادامه"),
    "Cancel": ("Avbryt", "Avbryt", "Annuller", "Abbrechen", "Cancelar", "Annuler", "Anuluj", "Скасувати",
        "لغو"),
    "Ready": ("Klar", "Redo", "Klar", "Bereit", "Listo", "Prêt", "Gotowe", "Готово",
        "آماده"),
    "Pick a file to start": (
        "Velg en fil for å starte", "Välj en fil för att börja", "Vælg en fil for at begynde",
        "Wählen Sie eine Datei, um zu beginnen", "Elige un archivo para empezar",
        "Choisissez un fichier pour commencer", "Wybierz plik, aby rozpocząć", "Виберіть файл, щоб почати",
        "برای شروع یک فایل انتخاب کنید"),
    "Transcript": (
        "Transkripsjon", "Transkription", "Transskription", "Transkript",
        "Transcripción", "Transcription", "Transkrypcja", "Транскрипт",
        "متن"),
    "Log": ("Logg", "Logg", "Log", "Protokoll", "Registro", "Journal", "Dziennik", "Журнал",
        "گزارش"),
    "Open folder": (
        "Åpne mappe", "Öppna mapp", "Åbn mappe", "Ordner öffnen",
        "Abrir carpeta", "Ouvrir le dossier", "Otwórz folder", "Відкрити папку",
        "باز کردن پوشه"),
    "Copy": ("Kopier", "Kopiera", "Kopiér", "Kopieren", "Copiar", "Copier", "Kopiuj", "Копіювати",
        "کپی"),
    "Copied ✓": (
        "Kopiert ✓", "Kopierat ✓", "Kopieret ✓", "Kopiert ✓",
        "Copiado ✓", "Copié ✓", "Skopiowano ✓", "Скопійовано ✓",
        "کپی شد ✓"),
    "The transcript appears here while Whisper works through the audio.": (
        "Transkripsjonen vises her mens Whisper jobber seg gjennom lyden.",
        "Transkriptionen visas här medan Whisper arbetar sig igenom ljudet.",
        "Transskriptionen vises her, mens Whisper arbejder sig gennem lyden.",
        "Das Transkript erscheint hier, während Whisper das Audio verarbeitet.",
        "La transcripción aparece aquí mientras Whisper procesa el audio.",
        "La transcription s'affiche ici pendant que Whisper traite l'audio.",
        "Transkrypcja pojawi się tutaj, gdy Whisper będzie przetwarzać nagranie.",
        "Транскрипт з'являтиметься тут, поки Whisper обробляє аудіо.",
        "وقتی Whisper صدا را پردازش می‌کند، متن اینجا نمایش داده می‌شود."),
    "Waiting for the first words…": (
        "Venter på de første ordene…", "Väntar på de första orden…", "Venter på de første ord…",
        "Warten auf die ersten Wörter…", "Esperando las primeras palabras…", "En attente des premiers mots…",
        "Oczekiwanie na pierwsze słowa…", "Очікування перших слів…",
        "در انتظار اولین کلمات…"),
    "(Whisper found no speech in this file.)": (
        "(Whisper fant ingen tale i denne filen.)",
        "(Whisper hittade inget tal i filen.)",
        "(Whisper fandt ingen tale i filen.)",
        "(Whisper hat in dieser Datei keine Sprache gefunden.)",
        "(Whisper no encontró voz en este archivo.)",
        "(Whisper n'a trouvé aucune parole dans ce fichier.)",
        "(Whisper nie znalazł mowy w tym pliku.)",
        "(Whisper не знайшов мовлення в цьому файлі.)",
        "(Whisper در این فایل گفتاری پیدا نکرد.)"),
    "Couldn't start Whisper": (
        "Kunne ikke starte Whisper", "Kunde inte starta Whisper", "Kunne ikke starte Whisper",
        "Whisper konnte nicht gestartet werden", "No se pudo iniciar Whisper", "Impossible de lancer Whisper",
        "Nie udało się uruchomić Whisper", "Не вдалося запустити Whisper",
        "Whisper اجرا نشد"),
    "Loading model": (
        "Laster modell", "Laddar modell", "Indlæser model", "Modell wird geladen",
        "Cargando modelo", "Chargement du modèle", "Ładowanie modelu", "Завантаження моделі",
        "در حال بارگذاری مدل"),
    "{model} · auto-detect language": (
        "{model} · gjenkjenn språk automatisk", "{model} · identifiera språk automatiskt",
        "{model} · genkend sprog automatisk", "{model} · Sprache automatisch erkennen",
        "{model} · detección automática del idioma", "{model} · détection automatique de la langue",
        "{model} · automatyczne rozpoznawanie języka", "{model} · автоматичне визначення мови",
        "{model} · تشخیص خودکار زبان"),
    "Downloading the {model} model": (
        "Laster ned modellen {model}", "Laddar ner modellen {model}", "Henter modellen {model}",
        "Modell {model} wird heruntergeladen", "Descargando el modelo {model}",
        "Téléchargement du modèle {model}", "Pobieranie modelu {model}", "Завантаження моделі {model}",
        "در حال دانلود مدل {model}"),
    "Connecting…": (
        "Kobler til…", "Ansluter…", "Opretter forbindelse…", "Verbindung wird hergestellt…",
        "Conectando…", "Connexion…", "Łączenie…", "Підключення…",
        "در حال اتصال…"),
    "{done} of {total} · {speed}/s": (
        "{done} av {total} · {speed}/s", "{done} av {total} · {speed}/s", "{done} af {total} · {speed}/s",
        "{done} von {total} · {speed}/s", "{done} de {total} · {speed}/s", "{done} sur {total} · {speed}/s",
        "{done} z {total} · {speed}/s", "{done} з {total} · {speed}/s",
        "{done} از {total} · {speed}/s"),
    "Model downloaded": (
        "Modellen er lastet ned", "Modellen har laddats ner", "Modellen er hentet", "Modell heruntergeladen",
        "Modelo descargado", "Modèle téléchargé", "Model pobrany", "Модель завантажено",
        "مدل دانلود شد"),
    "{model} is ready": (
        "{model} er klar", "{model} är redo", "{model} er klar", "{model} ist bereit",
        "{model} está listo", "{model} est prêt", "{model} jest gotowy", "{model} готова",
        "{model} آماده است"),
    "Download cancelled": (
        "Nedlastingen ble avbrutt", "Nedladdningen avbröts", "Hentningen blev annulleret",
        "Download abgebrochen", "Descarga cancelada", "Téléchargement annulé", "Pobieranie anulowane",
        "Завантаження скасовано",
        "دانلود لغو شد"),
    "{model} wasn't downloaded": (
        "{model} ble ikke lastet ned", "{model} laddades inte ner", "{model} blev ikke hentet",
        "{model} wurde nicht heruntergeladen", "{model} no se descargó", "{model} n'a pas été téléchargé",
        "Model {model} nie został pobrany", "{model} не завантажено",
        "{model} دانلود نشد"),
    "Download failed": (
        "Nedlastingen mislyktes", "Nedladdningen misslyckades", "Hentningen mislykkedes",
        "Download fehlgeschlagen", "Error en la descarga", "Échec du téléchargement",
        "Pobieranie nie powiodło się", "Не вдалося завантажити",
        "دانلود ناموفق بود"),
    "Transcribing": (
        "Transkriberer", "Transkriberar", "Transskriberer", "Transkription läuft",
        "Transcribiendo", "Transcription en cours", "Transkrypcja w toku", "Транскрибування",
        "در حال رونویسی"),
    "Audio length unknown, showing time transcribed": (
        "Ukjent lydlengde, viser transkribert tid",
        "Okänd ljudlängd, visar transkriberad tid",
        "Ukendt lydlængde, viser transskriberet tid",
        "Audiolänge unbekannt, angezeigt wird die transkribierte Zeit",
        "Duración desconocida; se muestra el tiempo transcrito",
        "Durée inconnue, affichage du temps transcrit",
        "Nieznana długość nagrania, pokazywany jest czas transkrypcji",
        "Тривалість невідома, показано транскрибований час",
        "طول صدا نامشخص است؛ زمان رونویسی‌شده نمایش داده می‌شود"),
    "Downloading model (first use only)": (
        "Laster ned modell (kun første gang)", "Laddar ner modell (endast första gången)",
        "Henter model (kun første gang)", "Modell wird heruntergeladen (nur beim ersten Mal)",
        "Descargando modelo (solo la primera vez)", "Téléchargement du modèle (première utilisation uniquement)",
        "Pobieranie modelu (tylko za pierwszym razem)", "Завантаження моделі (лише вперше)",
        "در حال دانلود مدل (فقط بار اول)"),
    "Detecting language": (
        "Gjenkjenner språk", "Identifierar språk", "Genkender sprog", "Sprache wird erkannt",
        "Detectando idioma", "Détection de la langue", "Rozpoznawanie języka", "Визначення мови",
        "در حال تشخیص زبان"),
    "Cancelled": (
        "Avbrutt", "Avbrutet", "Annulleret", "Abgebrochen", "Cancelado", "Annulé", "Anulowano", "Скасовано",
        "لغو شد"),
    "Whisper was stopped": (
        "Whisper ble stoppet", "Whisper stoppades", "Whisper blev stoppet", "Whisper wurde gestoppt",
        "Whisper se detuvo", "Whisper a été arrêté", "Whisper został zatrzymany", "Whisper зупинено",
        "Whisper متوقف شد"),
    "Done": ("Ferdig", "Klart", "Færdig", "Fertig", "Completado", "Terminé", "Ukończono", "Завершено",
        "انجام شد"),
    "Saved as {name} next to the audio file": (
        "Lagret som {name} ved siden av lydfilen", "Sparad som {name} bredvid ljudfilen",
        "Gemt som {name} ved siden af lydfilen", "Gespeichert als {name} neben der Audiodatei",
        "Guardado como {name} junto al archivo de audio", "Enregistré sous {name} à côté du fichier audio",
        "Zapisano jako {name} obok pliku audio", "Збережено як {name} поруч з аудіофайлом",
        "با نام {name} کنار فایل صوتی ذخیره شد"),
    "Failed": (
        "Mislyktes", "Misslyckades", "Mislykkedes", "Fehlgeschlagen", "Error", "Échec", "Niepowodzenie",
        "Помилка",
        "ناموفق"),
    "Exit code {rc}": (
        "Avslutningskode {rc}", "Slutkod {rc}", "Afslutningskode {rc}", "Exitcode {rc}",
        "Código de salida {rc}", "Code de sortie {rc}", "Kod wyjścia {rc}", "Код виходу {rc}",
        "کد خروج {rc}"),
    "Cancelling…": (
        "Avbryter…", "Avbryter…", "Annullerer…", "Wird abgebrochen…",
        "Cancelando…", "Annulation…", "Anulowanie…", "Скасування…",
        "در حال لغو…"),
    "Couldn't pause Whisper": (
        "Kunne ikke sette Whisper på pause", "Kunde inte pausa Whisper", "Kunne ikke sætte Whisper på pause",
        "Whisper konnte nicht angehalten werden", "No se pudo pausar Whisper",
        "Impossible de mettre Whisper en pause", "Nie udało się wstrzymać Whisper",
        "Не вдалося призупинити Whisper",
        "توقف موقت Whisper ممکن نشد"),
    "Couldn't resume Whisper": (
        "Kunne ikke fortsette Whisper", "Kunde inte återuppta Whisper", "Kunne ikke fortsætte Whisper",
        "Whisper konnte nicht fortgesetzt werden", "No se pudo reanudar Whisper",
        "Impossible de reprendre Whisper", "Nie udało się wznowić Whisper", "Не вдалося продовжити Whisper",
        "ادامهٔ Whisper ممکن نشد"),
    "Paused": (
        "Pauset", "Pausad", "På pause", "Angehalten", "En pausa", "En pause", "Wstrzymano", "Призупинено",
        "متوقف شده"),
    "Click Resume to continue where it stopped": (
        "Klikk Fortsett for å fortsette der den stoppet",
        "Klicka på Fortsätt för att fortsätta där det slutade",
        "Klik på Fortsæt for at fortsætte, hvor den stoppede",
        "Klicken Sie auf Fortsetzen, um an derselben Stelle weiterzumachen",
        "Haz clic en Reanudar para continuar donde se detuvo",
        "Cliquez sur Reprendre pour continuer là où il s'est arrêté",
        "Kliknij Wznów, aby kontynuować od miejsca zatrzymania",
        "Натисніть «Продовжити», щоб продовжити з місця зупинки",
        "برای ادامه از همان‌جا روی «ادامه» کلیک کنید"),

    # session panel
    "Session": ("Økt", "Session", "Session", "Sitzung", "Sesión", "Session", "Sesja", "Сеанс",
        "جلسه"),
    "Live stats for the current run": (
        "Direkte statistikk for gjeldende kjøring", "Livestatistik för den aktuella körningen",
        "Live-statistik for den aktuelle kørsel", "Live-Statistik für den aktuellen Durchlauf",
        "Estadísticas en directo de la ejecución actual", "Statistiques en direct de l'exécution en cours",
        "Statystyki na żywo bieżącego przebiegu", "Статистика поточного запуску наживо",
        "آمار زندهٔ اجرای فعلی"),
    "Elapsed": (
        "Medgått tid", "Förfluten tid", "Forløbet tid", "Verstrichen",
        "Transcurrido", "Écoulé", "Upłynęło", "Минуло",
        "سپری‌شده"),
    "since start": (
        "siden start", "sedan start", "siden start", "seit dem Start",
        "desde el inicio", "depuis le début", "od startu", "від початку",
        "از شروع"),
    "Time left": (
        "Tid igjen", "Tid kvar", "Tid tilbage", "Verbleibend",
        "Tiempo restante", "Temps restant", "Pozostało", "Залишилось",
        "زمان باقی‌مانده"),
    "estimate": (
        "anslag", "uppskattning", "skøn", "Schätzung", "estimación", "estimation", "szacunkowo", "оцінка",
        "تخمین"),
    "Finishes at": (
        "Ferdig kl.", "Klar kl.", "Færdig kl.", "Fertig um",
        "Termina a las", "Fin prévue à", "Koniec o", "Завершиться о",
        "پایان در"),
    "local time": (
        "lokal tid", "lokal tid", "lokal tid", "Ortszeit", "hora local", "heure locale", "czas lokalny",
        "місцевий час",
        "به وقت محلی"),
    "Speed": (
        "Hastighet", "Hastighet", "Hastighed", "Geschwindigkeit", "Velocidad", "Vitesse", "Szybkość",
        "Швидкість",
        "سرعت"),
    "audio time per second": (
        "lydtid per sekund", "ljudtid per sekund", "lydtid pr. sekund", "Audiozeit pro Sekunde",
        "tiempo de audio por segundo", "temps audio par seconde", "czas nagrania na sekundę",
        "час аудіо за секунду",
        "زمان صدا در هر ثانیه"),
    "CPU use": (
        "CPU-bruk", "CPU-användning", "CPU-forbrug", "CPU-Auslastung",
        "Uso de CPU", "Utilisation CPU", "Użycie CPU", "Використання ЦП",
        "مصرف CPU"),
    "Whisper, of the whole CPU": (
        "Whisper, av hele CPU-en", "Whisper, av hela processorn", "Whisper, af hele CPU'en",
        "Whisper, der gesamten CPU", "Whisper, de toda la CPU", "Whisper, sur tout le processeur",
        "Whisper, całego procesora", "Whisper, від усього ЦП",
        "Whisper، از کل CPU"),
    "Memory use": (
        "Minnebruk", "Minnesanvändning", "Hukommelsesforbrug", "Speichernutzung",
        "Uso de memoria", "Mémoire utilisée", "Użycie pamięci", "Використання пам'яті",
        "مصرف حافظه"),
    "Whisper, of {gb} GB": (
        "Whisper, av {gb} GB", "Whisper, av {gb} GB", "Whisper, af {gb} GB", "Whisper, von {gb} GB",
        "Whisper, de {gb} GB", "Whisper, sur {gb} GB", "Whisper, z {gb} GB", "Whisper, з {gb} GB",
        "Whisper، از {gb} GB"),

    # system
    "Your system": (
        "Ditt system", "Ditt system", "Dit system", "Ihr System",
        "Tu sistema", "Votre système", "Twój system", "Ваша система",
        "سیستم شما"),
    "Operating system": (
        "Operativsystem", "Operativsystem", "Styresystem", "Betriebssystem",
        "Sistema operativo", "Système d'exploitation", "System operacyjny", "Операційна система",
        "سیستم‌عامل"),
    "Processor": (
        "Prosessor", "Processor", "Processor", "Prozessor", "Procesador", "Processeur", "Procesor", "Процесор",
        "پردازنده"),
    "Threads": ("Tråder", "Trådar", "Tråde", "Threads", "Hilos", "Threads", "Wątki", "Потоки",
        "رشته‌ها"),
    "Memory": (
        "Minne", "Minne", "Hukommelse", "Arbeitsspeicher", "Memoria", "Mémoire", "Pamięć", "Пам'ять",
        "حافظه"),
    "Graphics": (
        "Grafikk", "Grafik", "Grafik", "Grafik", "Gráficos", "Graphique", "Grafika", "Графіка",
        "گرافیک"),
    "None found": (
        "Ingen funnet", "Inga hittades", "Ingen fundet", "Keine gefunden",
        "No se encontró ninguna", "Aucune trouvée", "Nie znaleziono", "Не знайдено",
        "چیزی پیدا نشد"),
    "Whisper on GPU": (
        "Whisper på GPU", "Whisper på GPU", "Whisper på GPU", "Whisper auf GPU",
        "Whisper en GPU", "Whisper sur GPU", "Whisper na GPU", "Whisper на GPU",
        "Whisper روی GPU"),
    "Yes · CUDA": (
        "Ja · CUDA", "Ja · CUDA", "Ja · CUDA", "Ja · CUDA", "Sí · CUDA", "Oui · CUDA", "Tak · CUDA", "Так · CUDA",
        "بله · CUDA"),
    "No · CPU only": (
        "Nei · kun CPU", "Nej · endast CPU", "Nej · kun CPU", "Nein · nur CPU",
        "No · solo CPU", "Non · CPU uniquement", "Nie · tylko CPU", "Ні · лише ЦП",
        "نه · فقط CPU"),
    "torch is not installed.": (
        "torch er ikke installert.", "torch är inte installerat.", "torch er ikke installeret.",
        "torch ist nicht installiert.", "torch no está instalado.", "torch n'est pas installé.",
        "torch nie jest zainstalowany.", "torch не встановлено.",
        "torch نصب نیست."),
    "The installed torch is a CPU-only build, so your NVIDIA card can't be used. "
    "See Requirements for the CUDA install command.": (
        "Den installerte torch-versjonen støtter bare CPU, så NVIDIA-kortet ditt kan ikke brukes. "
        "Se Krav for kommandoen som installerer CUDA-versjonen.",
        "Det installerade torch är en version endast för CPU, så ditt NVIDIA-kort kan inte användas. "
        "Se Krav för kommandot som installerar CUDA-versionen.",
        "Den installerede torch er en version kun til CPU, så dit NVIDIA-kort kan ikke bruges. "
        "Se Krav for kommandoen, der installerer CUDA-versionen.",
        "Das installierte torch ist eine reine CPU-Version, daher kann Ihre NVIDIA-Karte nicht genutzt "
        "werden. Den Befehl für die CUDA-Version finden Sie unter Voraussetzungen.",
        "El torch instalado es una versión solo para CPU, así que no se puede usar tu tarjeta NVIDIA. "
        "Consulta Requisitos para ver el comando que instala la versión con CUDA.",
        "Le torch installé est une version CPU uniquement : votre carte NVIDIA ne peut donc pas être "
        "utilisée. Consultez Prérequis pour la commande qui installe la version CUDA.",
        "Zainstalowany torch to wersja tylko dla CPU, więc karta NVIDIA nie może być używana. "
        "Polecenie instalujące wersję CUDA znajdziesz w sekcji Wymagania.",
        "Встановлений torch — версія лише для ЦП, тому вашу відеокарту NVIDIA не можна використати. "
        "Команду для встановлення версії з CUDA дивіться в розділі «Вимоги».",
        "torch نصب‌شده نسخهٔ فقط-CPU است، پس کارت NVIDIA شما قابل استفاده نیست. فرمان نصب CUDA را در بخش "
        "«پیش‌نیازها» ببینید."),
    "torch has CUDA support but can't reach the card. Check the NVIDIA driver.": (
        "torch har CUDA-støtte, men får ikke kontakt med kortet. Sjekk NVIDIA-driveren.",
        "torch har CUDA-stöd men når inte kortet. Kontrollera NVIDIA-drivrutinen.",
        "torch har CUDA-understøttelse, men kan ikke nå kortet. Kontrollér NVIDIA-driveren.",
        "torch unterstützt CUDA, erreicht die Karte aber nicht. Prüfen Sie den NVIDIA-Treiber.",
        "torch es compatible con CUDA, pero no puede acceder a la tarjeta. Revisa el controlador de NVIDIA.",
        "torch prend en charge CUDA mais n'accède pas à la carte. Vérifiez le pilote NVIDIA.",
        "torch obsługuje CUDA, ale nie może połączyć się z kartą. Sprawdź sterownik NVIDIA.",
        "torch підтримує CUDA, але не може звернутися до відеокарти. Перевірте драйвер NVIDIA.",
        "torch از CUDA پشتیبانی می‌کند اما به کارت دسترسی ندارد. درایور NVIDIA را بررسی کنید."),
    "Checking GPU…": (
        "Sjekker GPU…", "Kontrollerar GPU…", "Kontrollerer GPU…", "GPU wird geprüft…",
        "Comprobando GPU…", "Vérification du GPU…", "Sprawdzanie GPU…", "Перевірка GPU…",
        "در حال بررسی GPU…"),
    "Suggested model": (
        "Anbefalt modell", "Rekommenderad modell", "Anbefalet model", "Empfohlenes Modell",
        "Modelo recomendado", "Modèle recommandé", "Zalecany model", "Рекомендована модель",
        "مدل پیشنهادی"),
    "CPU · {threads} threads · {model}": (
        "CPU · {threads} tråder · {model}", "CPU · {threads} trådar · {model}",
        "CPU · {threads} tråde · {model}", "CPU · {threads} Threads · {model}",
        "CPU · {threads} hilos · {model}", "CPU · {threads} threads · {model}",
        "CPU · wątki: {threads} · {model}", "ЦП · потоків: {threads} · {model}",
        "CPU · {threads} رشته · {model}"),
    "CPU only": (
        "Kun CPU", "Endast CPU", "Kun CPU", "Nur CPU", "Solo CPU", "CPU uniquement", "Tylko CPU", "Лише ЦП",
        "فقط CPU"),

    # requirements
    "Requirements": (
        "Krav", "Krav", "Krav", "Voraussetzungen", "Requisitos", "Prérequis", "Wymagania", "Вимоги",
        "پیش‌نیازها"),
    "Python comes with your Linux distribution; its package manager keeps it updated.": (
        "Python følger med Linux-distribusjonen din; pakkebehandleren holder den oppdatert.",
        "Python följer med din Linux-distribution; dess pakethanterare håller det uppdaterat.",
        "Python følger med din Linux-distribution; dens pakkehåndtering holder det opdateret.",
        "Python gehört zu Ihrer Linux-Distribution; deren Paketverwaltung hält es aktuell.",
        "Python viene con tu distribución de Linux; su gestor de paquetes lo mantiene actualizado.",
        "Python est fourni avec votre distribution Linux ; son gestionnaire de paquets le tient à jour.",
        "Python jest częścią dystrybucji Linuksa; menedżer pakietów dba o jego aktualizacje.",
        "Python постачається з вашим дистрибутивом Linux; його менеджер пакетів оновлює Python.",
        "Python همراه توزیع لینوکس شما است و مدیر بستهٔ آن به‌روزش نگه می‌دارد."),
    "{same} is the latest {cycle} release.": (
        "{same} er den nyeste {cycle}-utgaven.", "{same} är den senaste {cycle}-versionen.",
        "{same} er den nyeste {cycle}-udgave.", "{same} ist die neueste {cycle}-Version.",
        "{same} es la última versión de {cycle}.", "{same} est la dernière version {cycle}.",
        "{same} to najnowsze wydanie {cycle}.", "{same} — найновіший випуск {cycle}.",
        "{same} جدیدترین نسخهٔ {cycle} است."),
    "{same} is the latest {cycle} release. Get it from python.org.": (
        "{same} er den nyeste {cycle}-utgaven. Last den ned fra python.org.",
        "{same} är den senaste {cycle}-versionen. Hämta den från python.org.",
        "{same} er den nyeste {cycle}-udgave. Hent den fra python.org.",
        "{same} ist die neueste {cycle}-Version. Laden Sie sie von python.org herunter.",
        "{same} es la última versión de {cycle}. Descárgala de python.org.",
        "{same} est la dernière version {cycle}. Téléchargez-la sur python.org.",
        "{same} to najnowsze wydanie {cycle}. Pobierz je z python.org.",
        "{same} — найновіший випуск {cycle}. Завантажте його з python.org.",
        "{same} جدیدترین نسخهٔ {cycle} است. آن را از python.org بگیرید."),
    "Python {version} is a separate install; Whisper and torch would need installing there again.": (
        "Python {version} er en separat installasjon; Whisper og torch må da installeres der på nytt.",
        "Python {version} är en separat installation; Whisper och torch måste då installeras där igen.",
        "Python {version} er en separat installation; Whisper og torch skal så installeres der igen.",
        "Python {version} ist eine separate Installation; Whisper und torch müssten dort erneut installiert "
        "werden.",
        "Python {version} es una instalación aparte; habría que volver a instalar Whisper y torch en ella.",
        "Python {version} est une installation distincte ; il faudrait y réinstaller Whisper et torch.",
        "Python {version} to osobna instalacja; Whisper i torch trzeba by w niej zainstalować ponownie.",
        "Python {version} — окреме встановлення; Whisper і torch довелося б установити там заново.",
        "Python {version} نصب جداگانه‌ای است؛ Whisper و torch باید آنجا دوباره نصب شوند."),
    "Needs Homebrew first: see brew.sh.": (
        "Krever Homebrew først: se brew.sh.", "Kräver Homebrew först: se brew.sh.",
        "Kræver Homebrew først: se brew.sh.", "Benötigt zuerst Homebrew: siehe brew.sh.",
        "Necesita Homebrew primero: consulta brew.sh.", "Nécessite d'abord Homebrew : voir brew.sh.",
        "Najpierw wymaga Homebrew: zobacz brew.sh.", "Спершу потрібен Homebrew: див. brew.sh.",
        "اول به Homebrew نیاز دارد: brew.sh را ببینید."),
    "FFmpeg comes from RPM Fusion: enable it first (rpmfusion.org).": (
        "FFmpeg kommer fra RPM Fusion: aktiver det først (rpmfusion.org).",
        "FFmpeg kommer från RPM Fusion: aktivera det först (rpmfusion.org).",
        "FFmpeg kommer fra RPM Fusion: aktivér det først (rpmfusion.org).",
        "FFmpeg stammt aus RPM Fusion: Aktivieren Sie es zuerst (rpmfusion.org).",
        "FFmpeg viene de RPM Fusion: actívalo primero (rpmfusion.org).",
        "FFmpeg provient de RPM Fusion : activez-le d'abord (rpmfusion.org).",
        "FFmpeg pochodzi z RPM Fusion: najpierw je włącz (rpmfusion.org).",
        "FFmpeg постачається з RPM Fusion: спершу увімкніть його (rpmfusion.org).",
        "FFmpeg از RPM Fusion می‌آید: اول آن را فعال کنید (rpmfusion.org)."),
    "Install ffmpeg with your distribution's package manager.": (
        "Installer ffmpeg med pakkebehandleren til distribusjonen din.",
        "Installera ffmpeg med din distributions pakethanterare.",
        "Installér ffmpeg med din distributions pakkehåndtering.",
        "Installieren Sie ffmpeg mit der Paketverwaltung Ihrer Distribution.",
        "Instala ffmpeg con el gestor de paquetes de tu distribución.",
        "Installez ffmpeg avec le gestionnaire de paquets de votre distribution.",
        "Zainstaluj ffmpeg menedżerem pakietów swojej dystrybucji.",
        "Установіть ffmpeg менеджером пакетів вашого дистрибутива.",
        "ffmpeg را با مدیر بستهٔ توزیع خود نصب کنید."),
    "Your distribution's FFmpeg works fine with Whisper.": (
        "FFmpeg fra distribusjonen din fungerer fint med Whisper.",
        "Din distributions FFmpeg fungerar bra med Whisper.",
        "Din distributions FFmpeg fungerer fint med Whisper.",
        "Das FFmpeg Ihrer Distribution funktioniert gut mit Whisper.",
        "El FFmpeg de tu distribución funciona bien con Whisper.",
        "Le FFmpeg de votre distribution fonctionne bien avec Whisper.",
        "FFmpeg z Twojej dystrybucji dobrze działa z Whisper.",
        "FFmpeg з вашого дистрибутива добре працює з Whisper.",
        "FFmpeg توزیع شما با Whisper به‌خوبی کار می‌کند."),
    "tkinterdnd2 (optional)": (
        "tkinterdnd2 (valgfri)", "tkinterdnd2 (valfritt)", "tkinterdnd2 (valgfri)", "tkinterdnd2 (optional)",
        "tkinterdnd2 (opcional)", "tkinterdnd2 (facultatif)", "tkinterdnd2 (opcjonalnie)",
        "tkinterdnd2 (необов'язково)",
        "tkinterdnd2 (اختیاری)"),
    "Lets you drop files onto the window. Restart the app after installing it.": (
        "Lar deg slippe filer på vinduet. Start appen på nytt etter at den er installert.",
        "Låter dig släppa filer på fönstret. Starta om appen efter installationen.",
        "Lader dig slippe filer på vinduet. Genstart appen efter installationen.",
        "Ermöglicht das Ablegen von Dateien im Fenster. Starten Sie die App nach der Installation neu.",
        "Te permite soltar archivos en la ventana. Reinicia la aplicación después de instalarlo.",
        "Permet de déposer des fichiers dans la fenêtre. Redémarrez l'application après l'installation.",
        "Pozwala upuszczać pliki na okno. Po instalacji uruchom aplikację ponownie.",
        "Дає змогу перетягувати файли у вікно. Після встановлення перезапустіть застосунок.",
        "امکان کشیدن و رها کردن فایل روی پنجره را می‌دهد. بعد از نصب، برنامه را دوباره اجرا کنید."),
    "Installed, but drag-and-drop didn't start. If you just installed it, restart the app.": (
        "Installert, men dra-og-slipp startet ikke. Hvis du nettopp installerte den, start appen på nytt.",
        "Installerat, men dra och släpp startade inte. Om du nyss installerade det, starta om appen.",
        "Installeret, men træk og slip startede ikke. Hvis du lige har installeret det, så genstart appen.",
        "Installiert, aber Drag-and-drop wurde nicht gestartet. Wenn Sie es gerade installiert haben, "
        "starten Sie die App neu.",
        "Instalado, pero arrastrar y soltar no se inició. Si acabas de instalarlo, reinicia la aplicación.",
        "Installé, mais le glisser-déposer n'a pas démarré. Si vous venez de l'installer, redémarrez "
        "l'application.",
        "Zainstalowano, ale przeciąganie i upuszczanie nie uruchomiło się. Jeśli właśnie go zainstalowano, "
        "uruchom aplikację ponownie.",
        "Встановлено, але перетягування не запустилося. Якщо ви щойно встановили його, перезапустіть "
        "застосунок.",
        "نصب شده، اما کشیدن و رها کردن شروع نشد. اگر تازه نصبش کرده‌اید، برنامه را دوباره اجرا کنید."),
    "CPU-only build. Install the CUDA build to use your NVIDIA card.": (
        "Versjon kun for CPU. Installer CUDA-versjonen for å bruke NVIDIA-kortet ditt.",
        "Version endast för CPU. Installera CUDA-versionen för att använda ditt NVIDIA-kort.",
        "Version kun til CPU. Installér CUDA-versionen for at bruge dit NVIDIA-kort.",
        "Reine CPU-Version. Installieren Sie die CUDA-Version, um Ihre NVIDIA-Karte zu nutzen.",
        "Versión solo para CPU. Instala la versión con CUDA para usar tu tarjeta NVIDIA.",
        "Version CPU uniquement. Installez la version CUDA pour utiliser votre carte NVIDIA.",
        "Wersja tylko dla CPU. Zainstaluj wersję CUDA, aby używać karty NVIDIA.",
        "Версія лише для ЦП. Установіть версію з CUDA, щоб використовувати відеокарту NVIDIA.",
        "نسخهٔ فقط-CPU. برای استفاده از کارت NVIDIA نسخهٔ CUDA را نصب کنید."),
    "Up to date": (
        "Oppdatert", "Uppdaterad", "Opdateret", "Aktuell", "Actualizado", "À jour", "Aktualny", "Актуально",
        "به‌روز"),
    "Update": (
        "Oppdater", "Uppdatera", "Opdatér", "Aktualisieren", "Actualizar", "Mettre à jour", "Aktualizuj",
        "Оновити",
        "به‌روزرسانی"),
    "Missing": ("Mangler", "Saknas", "Mangler", "Fehlt", "Falta", "Manquant", "Brak", "Відсутній",
        "موجود نیست"),
    "CPU build": (
        "CPU-versjon", "CPU-version", "CPU-version", "CPU-Version",
        "Versión CPU", "Version CPU", "Wersja CPU", "Версія для ЦП",
        "نسخهٔ CPU"),
    "Couldn't check": (
        "Kunne ikke sjekke", "Kunde inte kontrollera", "Kunne ikke kontrollere", "Prüfung nicht möglich",
        "No se pudo comprobar", "Vérification impossible", "Nie sprawdzono", "Не вдалося перевірити",
        "بررسی ممکن نشد"),
    "Optional": (
        "Valgfri", "Valfritt", "Valgfri", "Optional", "Opcional", "Facultatif", "Opcjonalne", "Необов'язково",
        "اختیاری"),
    "Commands for {os}": (
        "Kommandoer for {os}", "Kommandon för {os}", "Kommandoer til {os}", "Befehle für {os}",
        "Comandos para {os}", "Commandes pour {os}", "Polecenia dla {os}", "Команди для {os}",
        "فرمان‌ها برای {os}"),
    "Installed {version}": (
        "Installert {version}", "Installerad {version}", "Installeret {version}", "Installiert {version}",
        "Instalado {version}", "Installé {version}", "Zainstalowano {version}", "Встановлено {version}",
        "نصب‌شده {version}"),
    "Not installed": (
        "Ikke installert", "Inte installerad", "Ikke installeret", "Nicht installiert",
        "No instalado", "Non installé", "Nie zainstalowano", "Не встановлено",
        "نصب نشده"),
    "Latest {version}": (
        "Nyeste {version}", "Senaste {version}", "Nyeste {version}", "Neueste {version}",
        "Última {version}", "Dernière {version}", "Najnowsza {version}", "Найновіша {version}",
        "جدیدترین {version}"),
    "Click a button to run its command in a terminal, or click a command to copy it.": (
        "Klikk på en knapp for å kjøre kommandoen i en terminal, eller klikk på en kommando for å kopiere den.",
        "Klicka på en knapp för att köra kommandot i en terminal, eller klicka på ett kommando för att kopiera det.",
        "Klik på en knap for at køre kommandoen i en terminal, eller klik på en kommando for at kopiere den.",
        "Klicken Sie auf eine Schaltfläche, um den Befehl in einem Terminal auszuführen, oder auf einen Befehl, "
        "um ihn zu kopieren.",
        "Haz clic en un botón para ejecutar su comando en una terminal, o en un comando para copiarlo.",
        "Cliquez sur un bouton pour exécuter sa commande dans un terminal, ou sur une commande pour la copier.",
        "Kliknij przycisk, aby uruchomić polecenie w terminalu, albo kliknij polecenie, aby je skopiować.",
        "Натисніть кнопку, щоб виконати команду в терміналі, або натисніть команду, щоб скопіювати її.",
        "روی یک دکمه کلیک کنید تا فرمانش در ترمینال اجرا شود، یا روی فرمان کلیک کنید تا کپی شود."),
    "Python is the programming language Whisper Runner and Whisper are written in, so it runs both. Keeping it on the latest release of your version (for example 3.13) gives you bug and security fixes. A newer version (for example 3.14) is a separate install, where Whisper and torch would need installing again.": (
        "Python er programmeringsspråket Whisper Runner og Whisper er skrevet i, så det kjører begge. Holder du det på nyeste utgave av versjonen din (for eksempel 3.13), får du feil- og sikkerhetsrettinger. En nyere versjon (for eksempel 3.14) er en egen installasjon, der Whisper og torch må installeres på nytt.",
        "Python är programspråket som Whisper Runner och Whisper är skrivna i, så det kör båda. Håller du det på den senaste utgåvan av din version (till exempel 3.13) får du fel- och säkerhetsrättningar. En nyare version (till exempel 3.14) är en separat installation, där Whisper och torch måste installeras igen.",
        "Python er det programmeringssprog, Whisper Runner og Whisper er skrevet i, så det kører dem begge. Holder du det på den nyeste udgave af din version (for eksempel 3.13), får du fejl- og sikkerhedsrettelser. En nyere version (for eksempel 3.14) er en separat installation, hvor Whisper og torch skal installeres igen.",
        "Python ist die Programmiersprache, in der Whisper Runner und Whisper geschrieben sind; es führt beide aus. Mit der neuesten Ausgabe Ihrer Version (zum Beispiel 3.13) erhalten Sie Fehler- und Sicherheitskorrekturen. Eine neuere Version (zum Beispiel 3.14) ist eine eigene Installation, in der Whisper und torch neu installiert werden müssten.",
        "Python es el lenguaje de programación en el que están escritos Whisper Runner y Whisper, así que ejecuta ambos. Si lo mantienes en la última versión de tu rama (por ejemplo 3.13), recibes correcciones de errores y de seguridad. Una versión más nueva (por ejemplo 3.14) es una instalación aparte, en la que habría que volver a instalar Whisper y torch.",
        "Python est le langage de programmation dans lequel Whisper Runner et Whisper sont écrits ; c'est lui qui les exécute. En le gardant à la dernière mise à jour de votre version (par exemple 3.13), vous recevez les correctifs de bugs et de sécurité. Une version plus récente (par exemple 3.14) est une installation séparée, où il faudrait réinstaller Whisper et torch.",
        "Python to język programowania, w którym napisano Whisper Runner i Whisper, więc to on je uruchamia. Jeśli trzymasz najnowsze wydanie swojej wersji (na przykład 3.13), dostajesz poprawki błędów i bezpieczeństwa. Nowsza wersja (na przykład 3.14) to osobna instalacja, w której trzeba by ponownie zainstalować Whisper i torch.",
        "Python — це мова програмування, якою написані Whisper Runner і Whisper, тож саме він їх запускає. Якщо тримати його на найновішому випуску вашої версії (наприклад, 3.13), ви отримуєте виправлення помилок і безпеки. Новіша версія (наприклад, 3.14) — це окреме встановлення, у якому Whisper і torch довелося б встановити знову.",
        "Python زبان برنامه‌نویسی‌ای است که Whisper Runner و Whisper با آن نوشته شده‌اند، پس هر دو را اجرا "
        "می‌کند. اگر آن را روی جدیدترین انتشار نسخهٔ خود (مثلاً 3.13) نگه دارید، اصلاحات اشکال و امنیتی را "
        "دریافت می‌کنید. نسخهٔ جدیدتر (مثلاً 3.14) نصب جداگانه‌ای است که Whisper و torch باید در آن دوباره نصب "
        "شوند."),
    "OpenAI Whisper is the speech recognition that turns what is said in a recording into text. It downloads the model you choose (tiny to large-v3) the first time and runs it on this computer. Your recordings are never uploaded.": (
        "OpenAI Whisper er talegjenkjenningen som gjør det som blir sagt i et opptak, om til tekst. Den laster ned modellen du velger (tiny til large-v3) første gang, og kjører den på denne datamaskinen. Opptakene dine lastes aldri opp.",
        "OpenAI Whisper är taligenkänningen som gör om det som sägs i en inspelning till text. Den laddar ner modellen du väljer (tiny till large-v3) första gången och kör den på den här datorn. Dina inspelningar laddas aldrig upp.",
        "OpenAI Whisper er den talegenkendelse, der laver det, der bliver sagt i en optagelse, om til tekst. Den henter den model, du vælger (tiny til large-v3), første gang og kører den på denne computer. Dine optagelser bliver aldrig uploadet.",
        "OpenAI Whisper ist die Spracherkennung, die das Gesprochene einer Aufnahme in Text umwandelt. Sie lädt das gewählte Modell (tiny bis large-v3) beim ersten Mal herunter und führt es auf diesem Computer aus. Ihre Aufnahmen werden nie hochgeladen.",
        "OpenAI Whisper es el reconocimiento de voz que convierte en texto lo que se dice en una grabación. Descarga el modelo que eliges (de tiny a large-v3) la primera vez y lo ejecuta en este ordenador. Tus grabaciones nunca se suben.",
        "OpenAI Whisper est la reconnaissance vocale qui transforme en texte ce qui est dit dans un enregistrement. Il télécharge le modèle choisi (de tiny à large-v3) la première fois et l'exécute sur cet ordinateur. Vos enregistrements ne sont jamais envoyés en ligne.",
        "OpenAI Whisper to rozpoznawanie mowy, które zamienia to, co powiedziano w nagraniu, na tekst. Za pierwszym razem pobiera wybrany model (od tiny do large-v3) i uruchamia go na tym komputerze. Twoje nagrania nigdy nie są wysyłane.",
        "OpenAI Whisper — це розпізнавання мовлення, яке перетворює сказане в записі на текст. Першого разу він завантажує вибрану модель (від tiny до large-v3) і запускає її на цьому комп'ютері. Ваші записи ніколи не вивантажуються.",
        "OpenAI Whisper سامانهٔ تشخیص گفتار است که آنچه در یک فایل ضبط‌شده گفته می‌شود را به متن تبدیل می‌کند. "
        "بار اول مدلی را که انتخاب می‌کنید (از tiny تا large-v3) دانلود می‌کند و روی همین رایانه اجرا می‌کند. "
        "فایل‌های شما هرگز آپلود نمی‌شوند."),
    "PyTorch (torch) is the library that does Whisper's heavy calculations. It can run on the processor (CPU) or, with the CUDA build, on an NVIDIA graphics card, which is many times faster. On Windows the standard build uses only the CPU, so if you have an NVIDIA card, install the CUDA build.": (
        "PyTorch (torch) er biblioteket som gjør de tunge beregningene for Whisper. Det kan kjøre på prosessoren (CPU) eller, med CUDA-versjonen, på et NVIDIA-grafikkort, som er mange ganger raskere. På Windows bruker standardversjonen bare CPU-en, så har du et NVIDIA-kort, bør du installere CUDA-versjonen.",
        "PyTorch (torch) är biblioteket som gör Whispers tunga beräkningar. Det kan köras på processorn (CPU) eller, med CUDA-versionen, på ett NVIDIA-grafikkort, vilket är många gånger snabbare. På Windows använder standardversionen bara processorn, så har du ett NVIDIA-kort bör du installera CUDA-versionen.",
        "PyTorch (torch) er det bibliotek, der laver Whispers tunge beregninger. Det kan køre på processoren (CPU) eller, med CUDA-versionen, på et NVIDIA-grafikkort, hvilket er mange gange hurtigere. På Windows bruger standardversionen kun processoren, så har du et NVIDIA-kort, bør du installere CUDA-versionen.",
        "PyTorch (torch) ist die Bibliothek, die Whispers aufwendige Berechnungen ausführt. Sie läuft auf dem Prozessor (CPU) oder, mit der CUDA-Version, auf einer NVIDIA-Grafikkarte, was um ein Vielfaches schneller ist. Unter Windows nutzt die Standardversion nur die CPU; wenn Sie eine NVIDIA-Karte haben, installieren Sie daher die CUDA-Version.",
        "PyTorch (torch) es la biblioteca que hace los cálculos pesados de Whisper. Puede funcionar en el procesador (CPU) o, con la versión CUDA, en una tarjeta gráfica NVIDIA, que es muchas veces más rápida. En Windows la versión estándar solo usa la CPU, así que si tienes una tarjeta NVIDIA, instala la versión CUDA.",
        "PyTorch (torch) est la bibliothèque qui effectue les calculs lourds de Whisper. Elle peut fonctionner sur le processeur (CPU) ou, avec la version CUDA, sur une carte graphique NVIDIA, bien plus rapide. Sous Windows, la version standard n'utilise que le CPU : si vous avez une carte NVIDIA, installez la version CUDA.",
        "PyTorch (torch) to biblioteka, która wykonuje ciężkie obliczenia Whispera. Może działać na procesorze (CPU) albo, w wersji CUDA, na karcie graficznej NVIDIA, co jest wielokrotnie szybsze. W systemie Windows standardowa wersja używa tylko procesora, więc jeśli masz kartę NVIDIA, zainstaluj wersję CUDA.",
        "PyTorch (torch) — це бібліотека, яка виконує важкі обчислення Whisper. Вона може працювати на процесорі (CPU) або, у версії CUDA, на відеокарті NVIDIA, що в рази швидше. У Windows стандартна версія використовує лише процесор, тож якщо у вас є карта NVIDIA, встановіть версію CUDA.",
        "PyTorch (torch) کتابخانه‌ای است که محاسبات سنگین Whisper را انجام می‌دهد. می‌تواند روی پردازنده (CPU) "
        "یا، با نسخهٔ CUDA، روی کارت گرافیک NVIDIA اجرا شود که چندین برابر سریع‌تر است. در ویندوز نسخهٔ "
        "استاندارد فقط از CPU استفاده می‌کند، پس اگر کارت NVIDIA دارید، نسخهٔ CUDA را نصب کنید."),
    "FFmpeg is a program that reads almost every audio and video format. Whisper needs it to turn your recording into plain audio before transcribing, so without it nothing can be transcribed. Whisper Runner also uses it to find the recording's length.": (
        "FFmpeg er et program som leser nesten alle lyd- og videoformater. Whisper trenger det for å gjøre opptaket om til ren lyd før transkriberingen, så uten det kan ingenting transkriberes. Whisper Runner bruker det også til å finne lengden på opptaket.",
        "FFmpeg är ett program som läser nästan alla ljud- och videoformat. Whisper behöver det för att göra om inspelningen till rent ljud före transkriberingen, så utan det kan ingenting transkriberas. Whisper Runner använder det också för att ta reda på inspelningens längd.",
        "FFmpeg er et program, der kan læse næsten alle lyd- og videoformater. Whisper skal bruge det til at lave optagelsen om til ren lyd før transskriptionen, så uden det kan intet transskriberes. Whisper Runner bruger det også til at finde optagelsens længde.",
        "FFmpeg ist ein Programm, das fast alle Audio- und Videoformate lesen kann. Whisper braucht es, um die Aufnahme vor der Transkription in reines Audio umzuwandeln; ohne FFmpeg kann nichts transkribiert werden. Whisper Runner ermittelt damit auch die Länge der Aufnahme.",
        "FFmpeg es un programa que lee casi cualquier formato de audio y vídeo. Whisper lo necesita para convertir tu grabación en audio simple antes de transcribirla, así que sin él no se puede transcribir nada. Whisper Runner también lo usa para saber cuánto dura la grabación.",
        "FFmpeg est un programme qui lit presque tous les formats audio et vidéo. Whisper en a besoin pour convertir votre enregistrement en audio brut avant la transcription : sans lui, rien ne peut être transcrit. Whisper Runner s'en sert aussi pour connaître la durée de l'enregistrement.",
        "FFmpeg to program, który odczytuje niemal każdy format audio i wideo. Whisper potrzebuje go, by przed transkrypcją zamienić nagranie na zwykły dźwięk, więc bez niego nic nie da się przetranskrybować. Whisper Runner używa go też, by sprawdzić długość nagrania.",
        "FFmpeg — це програма, яка читає майже будь-який аудіо- і відеоформат. Whisper потребує її, щоб перед транскрибуванням перетворити запис на звичайне аудіо, тож без неї нічого не транскрибується. Whisper Runner також визначає з її допомогою тривалість запису.",
        "FFmpeg برنامه‌ای است که تقریباً همهٔ قالب‌های صوتی و تصویری را می‌خواند. Whisper به آن نیاز دارد تا "
        "فایل شما را پیش از رونویسی به صدای ساده تبدیل کند، پس بدون آن هیچ چیزی رونویسی نمی‌شود. Whisper "
        "Runner از آن برای فهمیدن طول فایل هم استفاده می‌کند."),
    "tkinterdnd2 adds drag and drop to the window, so you can drop a recording onto the app instead of choosing it from a folder. It is optional: everything else works without it.": (
        "tkinterdnd2 legger til dra-og-slipp i vinduet, så du kan slippe et opptak på appen i stedet for å velge det fra en mappe. Det er valgfritt: alt annet virker uten det.",
        "tkinterdnd2 lägger till dra och släpp i fönstret, så att du kan släppa en inspelning på appen i stället för att välja den i en mapp. Det är valfritt: allt annat fungerar utan det.",
        "tkinterdnd2 tilføjer træk og slip til vinduet, så du kan slippe en optagelse på appen i stedet for at vælge den i en mappe. Det er valgfrit: alt andet virker uden det.",
        "tkinterdnd2 ergänzt das Fenster um Drag-and-drop, sodass Sie eine Aufnahme auf die App ziehen können, statt sie in einem Ordner auszuwählen. Es ist optional: Alles andere funktioniert auch ohne.",
        "tkinterdnd2 añade arrastrar y soltar a la ventana, para que puedas soltar una grabación en la app en lugar de elegirla en una carpeta. Es opcional: todo lo demás funciona sin él.",
        "tkinterdnd2 ajoute le glisser-déposer à la fenêtre : vous pouvez déposer un enregistrement sur l'app au lieu de le choisir dans un dossier. Il est facultatif : tout le reste fonctionne sans lui.",
        "tkinterdnd2 dodaje do okna przeciąganie i upuszczanie, więc możesz upuścić nagranie na aplikację zamiast wybierać je z folderu. Jest opcjonalny: wszystko inne działa bez niego.",
        "tkinterdnd2 додає у вікно перетягування, тож ви можете кинути запис на застосунок замість того, щоб вибирати його в папці. Він необов'язковий: усе інше працює й без нього.",
        "tkinterdnd2 امکان کشیدن و رها کردن را به پنجره اضافه می‌کند تا بتوانید فایل را به‌جای انتخاب از پوشه، "
        "روی برنامه رها کنید. اختیاری است: بقیهٔ امکانات بدون آن هم کار می‌کنند."),
    "Run on": (
        "Kjør på",
        "Kör på",
        "Kør på",
        "Ausführen auf",
        "Ejecutar en",
        "Exécuter sur",
        "Uruchom na",
        "Запускати на",
        "اجرا روی"),
    "CPU · GPU not used": (
        "CPU · GPU brukes ikke",
        "CPU · GPU används inte",
        "CPU · GPU bruges ikke",
        "CPU · GPU nicht genutzt",
        "CPU · GPU sin usar",
        "CPU · GPU non utilisé",
        "CPU · GPU nieużywany",
        "CPU · GPU не використовується",
        "CPU · از GPU استفاده نمی‌شود"),
    "Not enough graphics memory": (
        "Ikke nok grafikkminne",
        "Inte tillräckligt grafikminne",
        "Ikke nok grafikhukommelse",
        "Nicht genug Grafikspeicher",
        "No hay suficiente memoria gráfica",
        "Mémoire graphique insuffisante",
        "Za mało pamięci graficznej",
        "Недостатньо відеопам'яті",
        "حافظهٔ گرافیکی کافی نیست"),
    "The {model} model needs about {need} GB of graphics memory, but your graphics card has {vram} GB, so it will probably fail on the GPU.\n\nRun it on the CPU instead? It's slower, but uses the computer's memory.\n\nYes: run on the CPU\nNo: try the GPU anyway\nCancel: choose another model": (
        'Modellen {model} trenger omtrent {need} GB grafikkminne, men grafikkortet ditt har {vram} GB, så den vil trolig mislykkes på GPU-en.\n\nKjøre den på CPU-en i stedet? Det går saktere, men bruker datamaskinens minne.\n\nJa: kjør på CPU-en\nNei: prøv GPU-en likevel\nAvbryt: velg en annen modell',
        'Modellen {model} behöver ungefär {need} GB grafikminne, men ditt grafikkort har {vram} GB, så den misslyckas troligen på GPU:n.\n\nKöra den på processorn i stället? Det går långsammare, men använder datorns minne.\n\nJa: kör på processorn\nNej: försök med GPU:n ändå\nAvbryt: välj en annan modell',
        "Modellen {model} skal bruge omkring {need} GB grafikhukommelse, men dit grafikkort har {vram} GB, så den vil sandsynligvis fejle på GPU'en.\n\nKøre den på processoren i stedet? Det går langsommere, men bruger computerens hukommelse.\n\nJa: kør på processoren\nNej: prøv GPU'en alligevel\nAnnuller: vælg en anden model",
        'Das Modell {model} braucht etwa {need} GB Grafikspeicher, Ihre Grafikkarte hat aber {vram} GB. Auf der GPU schlägt es daher wahrscheinlich fehl.\n\nStattdessen auf der CPU ausführen? Das ist langsamer, nutzt aber den Arbeitsspeicher des Computers.\n\nJa: auf der CPU ausführen\nNein: trotzdem die GPU versuchen\nAbbrechen: ein anderes Modell wählen',
        'El modelo {model} necesita unos {need} GB de memoria gráfica, pero tu tarjeta gráfica tiene {vram} GB, así que probablemente fallará en la GPU.\n\n¿Ejecutarlo en la CPU? Es más lento, pero usa la memoria del ordenador.\n\nSí: ejecutar en la CPU\nNo: probar la GPU de todos modos\nCancelar: elegir otro modelo',
        "Le modèle {model} a besoin d'environ {need} Go de mémoire graphique, mais votre carte graphique en a {vram} Go : il échouera probablement sur le GPU.\n\nL'exécuter plutôt sur le CPU ? C'est plus lent, mais cela utilise la mémoire de l'ordinateur.\n\nOui : exécuter sur le CPU\nNon : essayer quand même le GPU\nAnnuler : choisir un autre modèle",
        'Model {model} potrzebuje około {need} GB pamięci graficznej, a Twoja karta graficzna ma {vram} GB, więc na GPU prawdopodobnie się nie uda.\n\nUruchomić go na procesorze? To wolniejsze, ale korzysta z pamięci komputera.\n\nTak: uruchom na procesorze\nNie: mimo to spróbuj GPU\nAnuluj: wybierz inny model',
        "Моделі {model} потрібно близько {need} ГБ відеопам'яті, а ваша відеокарта має {vram} ГБ, тож на GPU вона, ймовірно, не запрацює.\n\nЗапустити її на процесорі? Це повільніше, але використовує пам'ять комп'ютера.\n\nТак: запустити на процесорі\nНі: однаково спробувати GPU\nСкасувати: вибрати іншу модель",
        "مدل {model} به حدود {need} GB حافظهٔ گرافیکی نیاز دارد، اما کارت گرافیک شما {vram} GB دارد، پس "
        "احتمالاً روی GPU ناموفق می‌شود.\n\nبه‌جای آن روی CPU اجرا شود؟ کندتر است، اما از حافظهٔ رایانه "
        "استفاده می‌کند.\n\nبله: اجرا روی CPU\nنه: با این حال GPU امتحان شود\nلغو: مدل دیگری انتخاب کنید"),
    "The graphics card ran out of memory. Choose a smaller model, or switch Run on to CPU.": (
        "Grafikkortet gikk tom for minne. Velg en mindre modell, eller sett Kjør på til CPU.",
        "Grafikkortet fick slut på minne. Välj en mindre modell, eller ställ Kör på på CPU.",
        "Grafikkortet løb tør for hukommelse. Vælg en mindre model, eller sæt Kør på til CPU.",
        "Der Grafikkarte ist der Speicher ausgegangen. Wählen Sie ein kleineres Modell oder stellen Sie Ausführen auf auf CPU.",
        "La tarjeta gráfica se quedó sin memoria. Elige un modelo más pequeño o cambia Ejecutar en a CPU.",
        "La carte graphique manque de mémoire. Choisissez un modèle plus petit ou passez Exécuter sur à CPU.",
        "Karcie graficznej zabrakło pamięci. Wybierz mniejszy model albo przełącz Uruchom na na CPU.",
        "Відеокарті забракло пам'яті. Виберіть меншу модель або перемкніть Запускати на на CPU.",
        "حافظهٔ کارت گرافیک تمام شد. مدل کوچک‌تری انتخاب کنید، یا «اجرا روی» را روی CPU بگذارید."),
    "Restart app": (
        "Start appen på nytt", "Starta om appen", "Genstart appen", "App neu starten", "Reiniciar la app",
        "Redémarrer l'app", "Uruchom ponownie", "Перезапустити",
        "اجرای دوبارهٔ برنامه"),
    "When the command has finished, restart Whisper Runner to check again.": (
        "Når kommandoen er ferdig, start Whisper Runner på nytt for å sjekke igjen.",
        "När kommandot är klart, starta om Whisper Runner för att kontrollera igen.",
        "Når kommandoen er færdig, så genstart Whisper Runner for at kontrollere igen.",
        "Wenn der Befehl fertig ist, starten Sie Whisper Runner neu, um erneut zu prüfen.",
        "Cuando el comando termine, reinicia Whisper Runner para volver a comprobar.",
        "Une fois la commande terminée, redémarrez Whisper Runner pour vérifier à nouveau.",
        "Gdy polecenie się zakończy, uruchom ponownie Whisper Runner, aby sprawdzić jeszcze raz.",
        "Коли команда завершиться, перезапустіть Whisper Runner, щоб перевірити знову.",
        "وقتی فرمان تمام شد، Whisper Runner را دوباره اجرا کنید تا دوباره بررسی شود."),
    "Finish or cancel the transcription or the model download first.": (
        "Fullfør eller avbryt transkripsjonen eller modellnedlastingen først.",
        "Slutför eller avbryt transkriberingen eller modellnedladdningen först.",
        "Afslut eller annullér transskriptionen eller modeldownloaden først.",
        "Schließen Sie zuerst die Transkription oder den Modell-Download ab oder brechen Sie sie ab.",
        "Primero termina o cancela la transcripción o la descarga del modelo.",
        "Terminez ou annulez d'abord la transcription ou le téléchargement du modèle.",
        "Najpierw zakończ lub anuluj transkrypcję albo pobieranie modelu.",
        "Спершу завершіть або скасуйте транскрибування чи завантаження моделі.",
        "اول رونویسی یا دانلود مدل را تمام یا لغو کنید."),
    "Install": (
        "Installer", "Installera", "Installér", "Installieren", "Instalar", "Installer", "Zainstaluj",
        "Встановити",
        "نصب"),
    "Install CUDA build": (
        "Installer CUDA-versjon", "Installera CUDA-version", "Installér CUDA-version", "CUDA-Version installieren",
        "Instalar versión CUDA", "Installer la version CUDA", "Zainstaluj wersję CUDA", "Встановити версію CUDA",
        "نصب نسخهٔ CUDA"),
    "Couldn't open a terminal. The command is copied.": (
        "Kunne ikke åpne en terminal. Kommandoen er kopiert.",
        "Kunde inte öppna en terminal. Kommandot är kopierat.",
        "Kunne ikke åbne en terminal. Kommandoen er kopieret.",
        "Terminal konnte nicht geöffnet werden. Der Befehl wurde kopiert.",
        "No se pudo abrir una terminal. El comando se ha copiado.",
        "Impossible d'ouvrir un terminal. La commande a été copiée.",
        "Nie udało się otworzyć terminala. Polecenie zostało skopiowane.",
        "Не вдалося відкрити термінал. Команду скопійовано.",
        "ترمینال باز نشد. فرمان کپی شد."),
    "{n} missing": (
        "{n} mangler", "{n} saknas", "{n} mangler", "Fehlend: {n}",
        "Faltan: {n}", "Manquants : {n}", "Brakujące: {n}", "Відсутні: {n}",
        "{n} مورد موجود نیست"),
    "1 update available": (
        "1 oppdatering tilgjengelig", "1 uppdatering tillgänglig", "1 opdatering tilgængelig",
        "1 Update verfügbar", "1 actualización disponible", "1 mise à jour disponible",
        "Dostępne aktualizacje: 1", "Доступні оновлення: 1",
        "۱ به‌روزرسانی موجود است"),
    "{n} updates available": (
        "{n} oppdateringer tilgjengelig", "{n} uppdateringar tillgängliga", "{n} opdateringer tilgængelige",
        "{n} Updates verfügbar", "{n} actualizaciones disponibles", "{n} mises à jour disponibles",
        "Dostępne aktualizacje: {n}", "Доступні оновлення: {n}",
        "{n} به‌روزرسانی موجود است"),
    "Installed · couldn't check online": (
        "Installert · kunne ikke sjekke på nett", "Installerat · kunde inte kontrollera online",
        "Installeret · kunne ikke kontrollere online", "Installiert · Online-Prüfung nicht möglich",
        "Instalado · no se pudo comprobar en línea", "Installé · vérification en ligne impossible",
        "Zainstalowano · nie udało się sprawdzić online", "Встановлено · не вдалося перевірити онлайн",
        "نصب‌شده · بررسی آنلاین ممکن نشد"),
    "All up to date": (
        "Alt er oppdatert", "Allt är uppdaterat", "Alt er opdateret", "Alles aktuell",
        "Todo actualizado", "Tout est à jour", "Wszystko aktualne", "Усе актуально",
        "همه به‌روز هستند"),

    # about
    "About": ("Om", "Om", "Om", "Info", "Acerca de", "À propos", "O programie", "Про програму",
        "درباره"),
    "About Whisper Runner": (
        "Om Whisper Runner", "Om Whisper Runner", "Om Whisper Runner", "Über Whisper Runner",
        "Acerca de Whisper Runner", "À propos de Whisper Runner", "O programie Whisper Runner",
        "Про Whisper Runner",
        "دربارهٔ Whisper Runner"),
    "Version {version}": (
        "Versjon {version}", "Version {version}", "Version {version}", "Version {version}",
        "Versión {version}", "Version {version}", "Wersja {version}", "Версія {version}",
        "نسخهٔ {version}"),
    "Whisper Runner transcribes audio and video files with OpenAI Whisper and shows the work as it "
    "happens: progress, time left, speed, and the transcript line by line. The transcript is saved as a "
    "text file next to the recording.\n\nEverything runs on this computer. Your recordings are never uploaded.": (
        "Whisper Runner transkriberer lyd- og videofiler med OpenAI Whisper og viser arbeidet mens det "
        "pågår: fremdrift, gjenværende tid, hastighet og transkripsjonen linje for linje. Transkripsjonen "
        "lagres som en tekstfil ved siden av opptaket.\n\nAlt kjøres på denne datamaskinen. Opptakene dine "
        "blir aldri lastet opp.",
        "Whisper Runner transkriberar ljud- och videofiler med OpenAI Whisper och visar arbetet medan det "
        "pågår: förlopp, återstående tid, hastighet och transkriptionen rad för rad. Transkriptionen sparas "
        "som en textfil bredvid inspelningen.\n\nAllt körs på den här datorn. Dina inspelningar laddas "
        "aldrig upp.",
        "Whisper Runner transskriberer lyd- og videofiler med OpenAI Whisper og viser arbejdet, mens det "
        "foregår: fremskridt, resterende tid, hastighed og transskriptionen linje for linje. "
        "Transskriptionen gemmes som en tekstfil ved siden af optagelsen.\n\nAlt kører på denne computer. "
        "Dine optagelser bliver aldrig uploadet.",
        "Whisper Runner transkribiert Audio- und Videodateien mit OpenAI Whisper und zeigt die Arbeit live: "
        "Fortschritt, verbleibende Zeit, Geschwindigkeit und das Transkript Zeile für Zeile. Das Transkript "
        "wird als Textdatei neben der Aufnahme gespeichert.\n\nAlles läuft auf diesem Computer. Ihre "
        "Aufnahmen werden nie hochgeladen.",
        "Whisper Runner transcribe archivos de audio y vídeo con OpenAI Whisper y muestra el trabajo mientras "
        "ocurre: progreso, tiempo restante, velocidad y la transcripción línea a línea. La transcripción se "
        "guarda como archivo de texto junto a la grabación.\n\nTodo se ejecuta en este equipo. Tus "
        "grabaciones nunca se suben.",
        "Whisper Runner transcrit des fichiers audio et vidéo avec OpenAI Whisper et montre le travail en "
        "direct : progression, temps restant, vitesse et transcription ligne par ligne. La transcription est "
        "enregistrée dans un fichier texte à côté de l'enregistrement.\n\nTout s'exécute sur cet ordinateur. "
        "Vos enregistrements ne sont jamais envoyés en ligne.",
        "Whisper Runner transkrybuje pliki audio i wideo za pomocą OpenAI Whisper i pokazuje pracę na "
        "bieżąco: postęp, pozostały czas, szybkość i transkrypcję wiersz po wierszu. Transkrypcja jest "
        "zapisywana jako plik tekstowy obok nagrania.\n\nWszystko działa na tym komputerze. Twoje nagrania "
        "nigdy nie są nigdzie wysyłane.",
        "Whisper Runner транскрибує аудіо- та відеофайли за допомогою OpenAI Whisper і показує роботу в "
        "реальному часі: прогрес, час, що залишився, швидкість і транскрипт рядок за рядком. Транскрипт "
        "зберігається як текстовий файл поруч із записом.\n\nУсе працює на цьому комп'ютері. Ваші записи "
        "ніколи нікуди не завантажуються.",
        "Whisper Runner فایل‌های صوتی و تصویری را با OpenAI Whisper رونویسی می‌کند و کار را همان لحظه نشان "
        "می‌دهد: پیشرفت، زمان باقی‌مانده، سرعت و متن، خط به خط. متن به‌صورت یک فایل متنی کنار فایل ضبط‌شده "
        "ذخیره می‌شود.\n\nهمه چیز روی همین رایانه اجرا می‌شود. فایل‌های شما هرگز آپلود نمی‌شوند."),
    "Checking for a newer version…": (
        "Ser etter en nyere versjon…", "Söker efter en nyare version…", "Søger efter en nyere version…",
        "Suche nach neuerer Version…", "Buscando una versión más reciente…",
        "Recherche d'une version plus récente…", "Szukanie nowszej wersji…", "Пошук новішої версії…",
        "در حال بررسی نسخهٔ جدیدتر…"),
    "You have the latest version.": (
        "Du har den nyeste versjonen.", "Du har den senaste versionen.", "Du har den nyeste version.",
        "Sie haben die neueste Version.", "Tienes la última versión.", "Vous avez la dernière version.",
        "Masz najnowszą wersję.", "У вас найновіша версія.",
        "جدیدترین نسخه را دارید."),
    "Version {version} is available. Get it from the project page below.": (
        "Versjon {version} er tilgjengelig. Last den ned fra prosjektsiden nedenfor.",
        "Version {version} finns. Hämta den från projektsidan nedan.",
        "Version {version} er tilgængelig. Hent den fra projektsiden nedenfor.",
        "Version {version} ist verfügbar. Sie erhalten sie auf der Projektseite unten.",
        "La versión {version} está disponible. Descárgala desde la página del proyecto, abajo.",
        "La version {version} est disponible. Téléchargez-la depuis la page du projet ci-dessous.",
        "Dostępna jest wersja {version}. Pobierz ją ze strony projektu poniżej.",
        "Доступна версія {version}. Завантажте її зі сторінки проєкту нижче.",
        "نسخهٔ {version} موجود است. آن را از صفحهٔ پروژه در زیر دریافت کنید."),
    "Couldn't check for a newer version. Are you online?": (
        "Kunne ikke se etter en nyere versjon. Er du koblet til internett?",
        "Kunde inte söka efter en nyare version. Är du ansluten till internet?",
        "Kunne ikke søge efter en nyere version. Er du online?",
        "Neuere Version konnte nicht gesucht werden. Sind Sie online?",
        "No se pudo buscar una versión más reciente. ¿Tienes conexión a internet?",
        "Impossible de rechercher une version plus récente. Êtes-vous connecté à Internet ?",
        "Nie udało się sprawdzić nowszej wersji. Czy masz połączenie z internetem?",
        "Не вдалося перевірити наявність новішої версії. Чи є підключення до інтернету?",
        "بررسی نسخهٔ جدیدتر ممکن نشد. آیا به اینترنت وصل هستید؟"),
    "Update available": (
        "Oppdatering tilgjengelig", "Uppdatering finns", "Opdatering tilgængelig", "Update verfügbar",
        "Actualización disponible", "Mise à jour disponible", "Dostępna aktualizacja", "Доступне оновлення",
        "به‌روزرسانی موجود است"),
    "Whisper Runner {version} is available.": (
        "Whisper Runner {version} er tilgjengelig.",
        "Whisper Runner {version} finns nu.",
        "Whisper Runner {version} er tilgængelig.",
        "Whisper Runner {version} ist verfügbar.",
        "Whisper Runner {version} está disponible.",
        "Whisper Runner {version} est disponible.",
        "Whisper Runner {version} jest już dostępny.",
        "Доступний Whisper Runner {version}.",
        "Whisper Runner {version} منتشر شده است."),
    "What's new": (
        "Hva er nytt",
        "Nyheter",
        "Hvad er nyt",
        "Was ist neu",
        "Novedades",
        "Nouveautés",
        "Co nowego",
        "Що нового",
        "چه چیزی تازه است"),
    "Skip this version": (
        "Hopp over denne versjonen", "Hoppa över den här versionen", "Spring denne version over",
        "Diese Version überspringen", "Omitir esta versión", "Ignorer cette version", "Pomiń tę wersję",
        "Пропустити цю версію",
        "رد کردن این نسخه"),
    "You won't be reminded about version {version}.": (
        "Du får ikke flere påminnelser om versjon {version}.",
        "Du påminns inte om version {version} igen.",
        "Du bliver ikke mindet om version {version} igen.",
        "Sie werden an Version {version} nicht mehr erinnert.",
        "No se te volverá a avisar de la versión {version}.",
        "Vous ne serez plus averti de la version {version}.",
        "Przypomnienia o wersji {version} zostały wyłączone.",
        "Нагадування про версію {version} вимкнено.",
        "دربارهٔ نسخهٔ {version} دوباره یادآوری نمی‌شود."),
    "Project page on GitHub": (
        "Prosjektside på GitHub", "Projektsida på GitHub", "Projektside på GitHub", "Projektseite auf GitHub",
        "Página del proyecto en GitHub", "Page du projet sur GitHub", "Strona projektu na GitHubie",
        "Сторінка проєкту на GitHub",
        "صفحهٔ پروژه در GitHub"),
    "MIT license": (
        "MIT-lisens", "MIT-licens", "MIT-licens", "MIT-Lizenz",
        "Licencia MIT", "Licence MIT", "Licencja MIT", "Ліцензія MIT",
        "مجوز MIT"),
    "Close": ("Lukk", "Stäng", "Luk", "Schließen", "Cerrar", "Fermer", "Zamknij", "Закрити",
        "بستن"),
}


TRANSLATIONS = {code: {en: texts[i] for en, texts in MESSAGES.items()} for i, code in enumerate(TRANSLATED)}
