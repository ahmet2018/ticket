# Discord Ticket Botu

Bu proje, Discord sunucunuz için bir ticket (destek) sistemi sağlayan, Render platformunda çalışmaya uyumlu, Flask tabanlı bir Discord botudur. Bot, kullanıcıların belirli kategoriler altında destek talepleri oluşturmasına olanak tanır ve bu talepleri yönetmek için basit bir arayüz sunar.

## Özellikler

- Slash komutları (`/ticket-setup`) ile kolay kurulum.
- Özelleştirilebilir ticket kategorileri (Şikayet & Soru, Partnerlik, Yetkili Alım, Ödeme).
- Açılan ve kapanan ticket'lar için loglama sistemi.
- Botun aktif kalmasını sağlayan Flask tabanlı bir "keep-alive" web sunucusu.
- Render platformunda kolay dağıtım için yapılandırma dosyaları.

## Kurulum Adımları

Botu kurmak ve çalıştırmak için aşağıdaki adımları takip edin:

### 1. Discord Bot Oluşturma ve Token Alma

1.  [Discord Developer Portal](https://discord.com/developers/applications) adresine gidin ve yeni bir uygulama oluşturun.
2.  Uygulamanıza bir isim verin.
3.  Sol menüden "Bot" sekmesine tıklayın ve "Add Bot" butonuna basarak bir bot oluşturun.
4.  Botunuzun `TOKEN`'ını kopyalayın. Bu token, botunuzun Discord API'sine bağlanması için gereklidir. **Bu token'ı kimseyle paylaşmayın!**
5.  "Privileged Gateway Intents" altında "MESSAGE CONTENT INTENT" ve "PRESENCE INTENT" (isteğe bağlı) seçeneklerini etkinleştirin.

### 2. Botu Sunucuya Ekleme

1.  Developer Portal'da uygulamanızın "OAuth2" sekmesine gidin.
2.  "URL Generator" altında "scopes" kısmından `bot` ve `applications.commands` seçeneklerini işaretleyin.
3.  "Bot Permissions" kısmından botunuz için gerekli yetkileri seçin. Minimum olarak şunlar gereklidir:
    - `Manage Channels` (Kanalları Yönet)
    - `Read Messages/View Channels` (Mesajları Oku/Kanalları Görüntüle)
    - `Send Messages` (Mesaj Gönder)
    - `Embed Links` (Bağlantı Yerleştir)
    - `Attach Files` (Dosya Ekle)
    - `Manage Roles` (Rolleri Yönet) - (Eğer ticket kanallarına özel rol atamaları yapacaksanız)
4.  Oluşturulan URL'yi kopyalayın ve tarayıcınızda açarak botu sunucunuza ekleyin.

### 3. Render Üzerinde Kurulum

Bu bot, Render platformunda sorunsuz çalışacak şekilde yapılandırılmıştır. Render, botunuzun 7/24 aktif kalmasını sağlayacaktır.

1.  Bu projenin dosyalarını bir GitHub/GitLab deposuna yükleyin.
2.  [Render Dashboard](https://dashboard.render.com/) adresine gidin ve yeni bir "Web Service" oluşturun.
3.  Oluşturduğunuz GitHub/GitLab deposunu Render'a bağlayın.
4.  Aşağıdaki yapılandırmaları yapın:
    -   **Name:** `discord-ticket-bot` (veya istediğiniz bir isim)
    -   **Region:** Size en yakın bölgeyi seçin.
    -   **Branch:** `main` (veya projenizin ana dalı)
    -   **Root Directory:** `/` (eğer dosyalar deponuzun kök dizinindeyse)
    -   **Runtime:** `Python 3`
    -   **Build Command:** `pip install -r requirements.txt`
    -   **Start Command:** `python main.py`
5.  **Environment Variables (Ortam Değişkenleri)** kısmına aşağıdaki değişkenleri ekleyin:
    -   `DISCORD_TOKEN`: Discord Developer Portal'dan aldığınız bot token'ı.
    -   `LOG_CHANNEL_ID`: Ticket loglarının gönderileceği Discord kanalının ID'si. (Bu ID'yi botu sunucunuza ekledikten sonra alabilirsiniz. Kanal ID'sini almak için Discord'da Geliştirici Modu'nu etkinleştirmeniz ve kanala sağ tıklayıp "ID'yi Kopyala" seçeneğini kullanmanız gerekir.)
    -   `PYTHON_VERSION`: `3.11.0` (veya kullandığınız Python sürümü)
6.  "Create Web Service" butonuna tıklayarak servisi oluşturun. Render, otomatik olarak botunuzu dağıtacak ve çalıştıracaktır.

### 4. Botu Kullanma

Botunuz Render üzerinde başarıyla dağıtıldıktan sonra Discord sunucunuza gelerek `/ticket-setup` komutunu kullanabilirsiniz.

`/ticket-setup` komutu iki parametre alır:

-   `kanal`: Ticket panelinin gönderileceği metin kanalı.
-   `log_kanali`: Ticket açma ve kapatma loglarının gönderileceği metin kanalı.

Örnek kullanım:

`/ticket-setup kanal:#destek log_kanali:#ticket-loglari`

Bu komutu çalıştırdıktan sonra, belirtilen kanalda bir ticket paneli mesajı belirecektir. Kullanıcılar bu paneldeki açılır menüyü kullanarak destek talebi oluşturabilirler.

## Dosya Yapısı

-   `main.py`: Discord botunun ana kodunu içerir. Slash komutları, ticket oluşturma ve kapatma mantığı burada bulunur.
-   `keep_alive.py`: Botun Render üzerinde sürekli aktif kalmasını sağlayan basit bir Flask web sunucusu içerir.
-   `requirements.txt`: Projenin bağımlılıklarını listeler (`discord.py`, `flask`, `gunicorn`).
-   `render.yaml`: Render platformu için hizmet yapılandırma dosyasını içerir.

## Önemli Notlar

-   Botunuzun `MESSAGE CONTENT INTENT` yetkisinin açık olduğundan emin olun.
-   `DISCORD_TOKEN` ve `LOG_CHANNEL_ID` ortam değişkenlerini Render üzerinde doğru bir şekilde ayarladığınızdan emin olun.
-   Botunuzun sunucunuzda gerekli kanal oluşturma ve mesaj gönderme yetkilerine sahip olduğundan emin olun.
