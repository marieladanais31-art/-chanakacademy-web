# Alineación web ↔ SIS: Full Enrollment en los estados ESA (diciembre 2026)

La web (`/scholarships/`, las 6 páginas de estado y `/matricula/`) ahora presenta **Full Enrollment K–12**
en AL, AZ, NH, SC, UT y WY. Florida **no cambia** (Home Education Support Program, Step Up / EMA).

El SIS (`chanak-sis`) copia los nombres de servicio de la web en `src/lib/billing/invoiceModel.js`
(`WEB_SERVICE_NAMES`, "nombres EXACTOS tal como los publica www.chanakacademy.org"). Mientras no se
actualice, **las facturas del SIS dirán "Monthly Virtual Academic Support Package"** y la web dirá
"Full Enrollment". Hay que cambiar ambos lados a la vez y, además, los listados dentro de ClassWallet
y Odyssey, porque la factura debe coincidir con la oferta aprobada en cada plataforma.

## 1. Qué cambió en la web

| Estado | Hub (matrícula) | Plataforma | Cobro | Servicios |
|---|---|---|---|---|
| Alabama | `AL-CHOOSE-CW` | ClassWallet | Trimestral por adelantado | Full Enrollment + ABC, English, Spanish |
| Arizona | `AZ-ESA-CW` | ClassWallet | Trimestral por adelantado (solo trimestral en la página) | Full Enrollment + ABC, English, Spanish |
| South Carolina | `SC-ESTF-CW` | ClassWallet | Trimestral por adelantado | Full Enrollment + ABC, English, Spanish (sin Life Skills independiente) |
| New Hampshire | `NH-EFA-CW` | ClassWallet | Trimestral por adelantado | Full Enrollment + ABC, English, Spanish |
| Utah | `UT-UFA-ODY` | Odyssey | Mensual dentro de Odyssey | Full Enrollment + ABC, English, Spanish, Life Skills $120, Bundle $520 |
| Wyoming | `WY-ESA-ODY` | Odyssey | Mensual dentro de Odyssey | Full Enrollment + ABC, English, Spanish, Life Skills $120 (sin bundle) |
| Florida | `FL-STEPUP-EMA` | EMA | Mensual | Sin cambios (IDs 20172869 / 20169280 / 20172870; cuota $295 ID 20174498 en revisión) |

Tarifas Full Enrollment: K–5 **$275/mes · $825/trimestre**; 6–8 **$320 · $960**; 9–12 **$365 · $1,095**;
cuota única **$295** (evaluación inicial y configuración); anual con cuota: $3,045 / $3,495 / $3,945.
Cursos: ABC $1,110/mes, English $240/mes, Spanish $240/mes, Life Skills $120/mes, Bundle $520/mes (solo Utah).

## 2. Códigos de servicio que envía la web a `/matricula/`

| Parámetro `service=` | Significado | Hubs |
|---|---|---|
| `ft-15`, `ft-68`, `ft-912` | Full Enrollment K–5 / 6–8 / 9–12 | AZ, AL, SC, NH, UT, WY |
| `abc`, `spanish-live`, `english-live` | Cursos independientes | AZ, AL, SC, NH, UT, WY |
| `lifeskills` | Taller Life Skills (Leadership, Ethics & Practical Life Skills) | UT, WY |
| `bundle` | Live Interactive Bundle | UT |
| `support-k5/68/912` | Florida (EMA) | FL |

Los enlaces antiguos `service=support-15/68/912` en hubs que no son Florida se interpretan ahora como `ft-*`
(los enlaces viejos siguen funcionando). `fulltime-*` también se acepta.

`program_type` que se guarda en el lead (`enviar-formulario.php`):
`us_homeschool_stepup_pep` (Florida) · `us_private_school_full` (cualquier `ft-*`) · `us_state_scholarship_other` (cursos independientes).
Antes Florida caía por error en `us_state_scholarship_other` (errata `FL-PEP-EMA`); ya está corregido.

## 3. Cambios que debe hacer el SIS (no aplicados aquí)

En `chanak-sis/src/lib/billing/invoiceModel.js`:

1. `PACKAGE = 'Monthly Virtual Academic Support Package'` → usar el nombre de Full Enrollment en `al`, `sc`, `nh`, `ut`, `wy`
   y `az` (ahora `Full-Time Online ... (School Year)`). Propuesta de nombre exacto, igual al de la web:
   `Full Enrollment K–12 – Elementary`, `Full Enrollment K–12 – Middle School`, `Full Enrollment K–12 – High School`.
   (Odyssey usaba guion corto `-`; confirma el nombre tal como quede publicado en cada plataforma.)
2. `REG_FEE = 'Annual Registration, Educational Assessment & ILP Setup'` → `One-time Initial Assessment & Academic Setup Fee`
   (cuota única, no anual).
3. Facturación de ClassWallet: **trimestral por adelantado** ($825 / $960 / $1,095) + cuota única $295 en la primera factura.
   Odyssey: mensual ($275 / $320 / $365). El generador mensual actual (`monthRange`, "las facturas se emiten el día 1 de cada mes")
   no cubre el trimestre de ClassWallet.
4. Añadir nombres de servicio para los cursos independientes (`abc`, `spanish-live`, `english-live`; y `lifeskills`, `bundle` en Odyssey)
   con los mismos nombres que la web (por ejemplo `Spanish Language & Literacy Live Classes (2x/week) - Monthly`).
5. `src/lib/regionalPrograms.js`: las descripciones de AL (`serviceKind: 'tutoring'`) y los demás hubs describen
   refuerzo/homeschool. Actualizarlas a Full Enrollment; `tutoring` está prohibida en documentos.

## 4. Pendiente fuera de este cambio

- **Listados en ClassWallet y Odyssey:** los nombres y precios de las ofertas aprobadas deben coincidir con la web y con el SIS.
- **Alabama:** `data/chanak-catalog.json` aún dice "adjusted to $2,000/student annual cap" en `billingLabel`; la web ya no lo menciona.
- **Página de inicio (`/`) y `assets/js/chanak-hubs.js`:** no se tocaron. Dos pruebas de `audit_compliance` (home) ya fallaban antes.
- **Dossiers PDF y `/tarifas/`:** no revisados.
