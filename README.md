# Filmler API

Kullanıcıların kendi film koleksiyonlarını yönetebildiği, FastAPI, SQLAlchemy ve JWT tabanlı REST API. Docker Compose ile PostgreSQL üzerinde çalışır; yerel geliştirmede isteğe bağlı olarak SQLite veya PostgreSQL kullanılabilir. Her kullanıcı yalnızca kendi filmlerine erişebilir.

## Özellikler

- Kullanıcı kaydı ve parola ile giriş
- JWT ile korunan film işlemleri (`SECRET_KEY` ortam değişkeni ile)
- Film ekleme, listeleme, detay görüntüleme, güncelleme ve silme
- Film listesini türe (`genre`) ve izlenme durumuna (`watched`) göre filtreleme
- Kullanıcı bazlı film erişimi
- Docker ve Docker Compose desteği
- Pytest ile otomatik testler

## Gereksinimler

- Docker ve Docker Compose, veya yerel geliştirme için Python 3.12+

## Docker ile çalıştırma

Proje kök dizininde `.env.example` dosyasını `.env` olarak kopyalayıp `SECRET_KEY` değerini güçlü bir anahtarla değiştirin:

```powershell
Copy-Item .env.example .env
```

Ardından servisleri başlatın:

```bash
docker compose up --build
```

API `http://localhost:8000` adresinde açılır. İnteraktif API belgeleri: `http://localhost:8000/docs`.

## Yerel kurulum ve çalıştırma

Proje klasöründe sanal ortam oluşturup etkinleştirin, `.env` dosyasını hazırlayın ve bağımlılıkları yükleyin:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
# macOS/Linux:
source .venv/bin/activate
cp .env.example .env

pip install -r requirements.txt
uvicorn main:app --reload
```

> Yerel geliştirmede `DATABASE_URL` verilmezse uygulama otomatik olarak `sqlite:///./films.db` kullanır. Yerel PostgreSQL kullanmak için `.env` içindeki `db` ana makine adını `localhost` yapabilirsiniz.

Sunucu `http://127.0.0.1:8000` adresinde açılır. İnteraktif API belgeleri: `http://127.0.0.1:8000/docs`.

## Kimlik doğrulama

Önce kullanıcı kaydı yapın. `/token` uç noktasına form verisi göndererek JWT alın. Korumalı isteklerde tokenı `Authorization: Bearer <token>` başlığıyla iletin.

```bash
curl -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d '{"username":"ayse","password":"guclu-parola"}'
curl -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "username=ayse&password=guclu-parola"
```

## API uç noktaları

| Yöntem | Yol | Açıklama |
|---|---|---|
| `POST` | `/register` | Kullanıcı kaydı; JSON alanları `username`, `password` |
| `POST` | `/token` | Form alanlarıyla giriş; erişim tokenı döndürür |
| `POST` | `/movies/` | Film ekler: `title`, `director`, `release_year`, `genre`, isteğe bağlı `watched` |
| `GET` | `/movies/` | Oturum açmış kullanıcının filmlerini listeler; `genre` ve `watched` filtreleri alır |
| `GET` | `/movies/{movie_id}` | Kullanıcının bir filminin ayrıntısını getirir |
| `PUT` | `/movies/{movie_id}` | Film alanlarının gönderilen kısmını günceller |
| `DELETE` | `/movies/{movie_id}` | Kullanıcının filmini siler |

Örnek film ekleme ve filtreli listeleme:

```bash
curl -X POST http://127.0.0.1:8000/movies/ -H "Authorization: Bearer <token>" -H "Content-Type: application/json" -d '{"title":"Interstellar","director":"Christopher Nolan","release_year":2014,"genre":"Sci-Fi","watched":true}'
curl "http://127.0.0.1:8000/movies/?genre=sci-fi&watched=true" -H "Authorization: Bearer <token>"
```

`genre` araması büyük/küçük harfe duyarsız kısmi eşleşme yapar. `watched` değeri `true` veya `false` olabilir. `watched` gönderilmezse yeni film varsayılan olarak izlenmemiş (`false`) kaydedilir. Başka kullanıcıya ait veya bulunmayan film için detay/güncelleme/silme yanıtı `404`'tür.

## Testler

```bash
pip install pytest httpx
pytest -q
```

Testler bellek içi SQLite veritabanı kullanır.

## Proje yapısı

```text
├── database.py         # Veritabanı bağlantısı ve oturum yönetimi
├── models.py           # User ve Movie SQLAlchemy modelleri
├── schemas.py          # İstek/yanıt Pydantic şemaları
├── main.py             # Kimlik doğrulama ve film uç noktaları
├── test_main.py        # Otomatik testler
├── Dockerfile          # API container tanımı
├── docker-compose.yml  # PostgreSQL + API servisleri
├── requirements.txt    # Python bağımlılıkları
├── .env.example        # Örnek ortam değişkenleri
├── .gitignore
└── README.md
```
