# Komşu Ağı — Cursor Yol Haritası ve Rules Paketi

> **Ödev Bilgileri**
> Ad Soyad: Mehmet Emin Ergen  Öğrenci No: ______________
> Ders: ______________________  Öğretim Elemanı: ______________________
> Ödev: Vize — Cursor IDE için yol haritası ve rules

Mahalle/site sakinlerinin yardımlaşma, duyuru, ilan ve etkinlik paylaşımı yaptığı bir **komşuluk sosyal ağı** için hazırlanmış; **Cursor IDE** ile geliştirmeye yönelik **Faz 0–12** yol haritası ve kural setidir (çekirdek 71 görev; Faz 10 backlog). Yanında çalışan bir Next.js 15 iskeleti vardır. `/acil` internet olmadan örnek sığınak ve “sinyal alınamıyor” uyarısını gösterir. Ürünün tamamı değildir.

## Kapsam ve Doğrulanabilirlik (önce bunu okuyun)
Güvenlik iddiaları kanıtsız bırakılmamıştır:

| Tür | Ne var | Durum |
|---|---|---|
| Çalıştırılıp geçen | CSP, rate limit, acil durum sinyali/kart; `pnpm test` 20/20 | ✅ |
| Ölçüldü | Public First Load JS **103 KB gz** (hedef ≤ 130 KB, `docs/PERF-BASELINE.md`) | ✅ |
| Yazıldı, çalıştırılmadı | Veritabanı şeması + RLS + **40** pgTAP testi (`supabase/`) | 🧪 `supabase test db` |
| Planlandı | MFA, auth, dosya yükleme, k6, ASVS madde tarama | 📋 ilgili görevde |

Her iddianın hangi dosya ve komutla doğrulanacağı: **`docs/VERIFICATION.md`**.

## Öne Çıkanlar
- **Güvenlik en üst öncelik:** tehdit modeli, RLS, nonce'lu CSP, hash'li davet kodları, append-only audit log, CI taramaları, her fazda 🔒 Güvenlik Kapısı.
- **Token dostu:** küçük görevler, "Bağlam Paketi", `.cursorignore`, diff odaklı çıktı, devir promptu.
- **Modern şablon:** Next.js 15, React 19, TypeScript strict, Tailwind, shadcn/ui, Supabase, Zod, next-intl, Vitest, Playwright.
- **Ölçülebilir:** KPI, kabul kriterleri, "Bitti" tanımı, riskler, ADR'ler; performans bütçesi ölçülmüş baseline'a bağlı.

## Paket İçeriği

| Dosya | Amaç |
|---|---|
| `ROADMAP.md` | Faz 0–12 yol haritası (KPI, risk, DoD, akış şeması) |
| `PROMPT.md` | Cursor'da kullanılan prompt seti ve tasarım yaklaşımı |
| `AGENTS.md` | Tüm AI araçları için kısa proje özeti |
| `.cursor/rules/*.mdc` | 8 Cursor kural dosyası |
| `.cursorignore` | AI bağlamından hariç tutulacak dosyalar |
| `docs/ARCHITECTURE.md` | Katmanlar, veri modeli, indeksler, SLO, rate limit katmanı |
| `docs/DECISIONS.md` | 10 mimari karar kaydı (ADR) |
| `docs/THREAT-MODEL.md` | STRIDE tehdit modeli (15 tehdit) |
| `docs/ASVS-L2-MAPPING.md` | ASVS 5.0 — 17 bölüm eşlemesi |
| `docs/SECURITY-CHECKLIST.md` | OWASP Top 10 + CSP + ASVS yayın öncesi liste |
| `docs/VERIFICATION.md` | İddia → kanıt tablosu ve bilinen sınırlar |
| `docs/PERF-BASELINE.md` | Public JS baseline: 103 KB gz |
| `docs/snippets/` | CSP referans parçaları (kanonik kod: `lib/security/`) |
| `app/`, `lib/`, `middleware.ts` | Next.js 15 iskeleti: env Zod, nonce CSP, güvenlik başlıkları |
| `messages/tr.json` | i18n (Türkçe) |
| `supabase/migrations/` | Referans şema + RLS + audit + rate limit + davet kodları |
| `supabase/tests/` | pgTAP RLS/güvenlik testleri (40 iddia) |
| `SECURITY.md` | Açık bildirimi ve olay müdahale planı |
| `.github/` | `ci.yml` + `security.yml` (action'lar SHA sabitli), Dependabot |

## Fazlar
0 Kurulum (+i18n, baseline) · 1 **Güvenlik çekirdeği** · 2 İçerik ve etkileşim · 3 Yardımlaşma/ilan/etkinlik · 4 Mesajlaşma ve moderasyon · 5 UI/UX cilası · 6 Performans · 7 Bildirim/arama/PWA · 8 Test ve güvenlik doğrulama · 9 Yayın ve bakım

## Kullanım
1. Yeni proje klasörüne bu dosyaları kopyalayın.
2. Cursor'da klasörü açın; `.cursor/rules` otomatik yüklenir.
3. `PROMPT.md` içindeki **Master Prompt** ile sohbeti başlatın.
4. `ROADMAP.md` görevlerini **sırayla, tek tek** verin; her görevde "Bağlam Paketi"ndeki dosyaları ekleyin.
5. Çalıştırmak: Node 22+, `pnpm install`, `.env.example` → `.env.local`, `pnpm dev`. `pnpm lint && pnpm typecheck && pnpm test`.
6. GitHub Action'ları SHA'ya sabittir (Görev 1.10). pgTAP henüz bu makinede koşturulmadı.

## Kriter Eşleşmesi

| Kriter | Karşılığı |
|---|---|
| Güvenlik | `01-security.mdc`, `06-security-review.mdc`, `07-database-rls.mdc`, `THREAT-MODEL.md`, `ASVS-L2-MAPPING.md`, Faz 1 + 8, her fazda güvenlik kapısı, CI, referans şema + testler |
| Hız/Performans | `02-performance.mdc`, `ARCHITECTURE.md` (indeksler, SLO), Faz 6, baseline'a bağlı bütçe, k6 |
| UI/UX | `03-ui-ux.mdc`, UI ve i18n ilk günden, 4 durum, WCAG AA, düşük sürtünmeli katılım (iki mod, MFA yalnızca moderatörde zorunlu) |
| Token dostu yol haritası | `04-token-friendly.mdc`, "Bağlam Paketi", `.cursorignore`, `PROMPT.md` devir promptu |
| Modern şablon | `05-modern-stack.mdc`, Next.js 15 + TS + Tailwind + shadcn/ui, `DECISIONS.md` |
