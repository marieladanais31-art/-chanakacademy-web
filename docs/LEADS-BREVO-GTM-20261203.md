# Captación de interesados — 2026-12-03

## Protección del proceso de matrícula
Esta actualización NO modifica SIS ni el puente `/matricula/`. Comparación literal de los `href` de matrícula de las cuatro páginas principales: **23/23 enlaces idénticos** antes y después.

## Implementado en la rama
- `assets/js/lead-capture.js`: formulario emergente de orientación, después de 18 segundos o intención de salida en escritorio; no reaparece después de cerrarlo. No se carga en `/matricula/` ni en el subdominio SIS. Descarga del dossier después de enviar la consulta; los enlaces originales permanecen accesibles si se cierra.
- `index.html`, `microschools/index.html`, `dual-diploma/index.html`, `off-campus/index.html`: carga del script y checkbox **opcional** de comunicaciones comerciales. El consentimiento de privacidad sobre la consulta es independiente.
- `assets/js/consent-tracking.js`: GTM `GTM-5Q759VMG` se carga exclusivamente tras consentimiento para analítica/marketing. Se preservan las integraciones anteriores de Google, Meta y Metricool; auditar posibles eventos duplicados dentro del contenedor GTM.
- Microschools: dos caminos comerciales, **mínimo 10 familias** y sin promesa de plazos.
- Dual Diploma: contacto visible `dualdiploma@chanakacademy.org`.

## Brevo — infraestructura que ya existía
El receptor PHP `/enviar-formulario.php` ya guardaba las solicitudes antes de enviar correos, emitía autorespuesta e integraba Brevo mediante `/_private/brevo-key.php`. **No se modificó ese receptor**, por ser compartido con otros formularios, incluida matrícula. La segmentación de este receptor usa IDs de lista:
- Off-Campus: 3
- Dual Diploma: 4
- Microschools: 6 (lista general existente; **no equivale todavía a una lista propia de Microschools**)
- Newsletter, exclusivamente con aceptación opcional: 7

**Pendiente con acceso a Brevo**: comprobar que la clave de API existe realmente en Hostinger, crear/confirmar listas con los nombres `Leads_Web_Microschools`, `Leads_Web_DualDiploma` y `Leads_Web_OffCampus`, recuperar sus identificadores reales y actualizar la configuración del receptor; comprobar automatización de bienvenida y tracker oficial. No afirmar que las listas ni el tracker estén creados.

## Google Tag Manager y privacidad
El identificador GTM proporcionado pertenece al contenedor `GTM-5Q759VMG`; la integración utiliza el endpoint real `gtm.js`, no mezcla un identificador GTM con un fragmento gtag incompatible. El consentimiento existente bloquea los scripts no esenciales hasta la aceptación; por ello una prueba de detección de Google sin consentir puede no reconocer la etiqueta.

## Comprobaciones que faltan antes de cerrar
1. Verificar despliegue en Hostinger (el repositorio describe webhook de GitHub a Hostinger, pero no se ha verificado su estado).
2. Probar envío real de un lead de prueba por cada ruta y recepción de la autorespuesta.
3. Verificar listas en Brevo y correos transaccionales.
4. Inspeccionar GTM Preview, Consent Mode, eventos y posibles duplicaciones.
5. Confirmar implementación GTM en otras páginas del sitio. Este cambio cubre inicialmente los cuatro principales destinos comerciales y cualquier página que importe el archivo compartido `consent-tracking.js`.
6. Vincular un enlace oficial de agenda de 15 minutos. No consta un enlace confirmado; se ofrece dossier y contacto.
7. Si las páginas se regeneran desde `chanak-landing`, trasladar estos cambios al código fuente para evitar que una exportación posterior los sobrescriba.
