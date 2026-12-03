# Activación real de las listas Brevo — Chanak

El PHP `enviar-formulario.php` conserva la gestión existente de formularios, registros y autorespuestas. Para las solicitudes de información **no vinculadas a matrícula**, admite ahora listas nuevas por programa sin modificar los flujos SIS.

## Estado

- Formulario de la web y API de Brevo existente: código conectado al receptor.
- Listas actuales codificadas: Off-Campus ID 3; Dual Diploma ID 4; Microschool comparte lista general ID 6.
- **No se han verificado** esos IDs contra la cuenta Brevo en esta sesión.
- Nuevas listas `Leads_Web_OffCampus`, `Leads_Web_DualDiploma`, `Leads_Web_Microschools`: su creación y sus IDs siguen pendientes de verificación.
- El servidor tiene soporte para clave privada `/_private/brevo-key.php`; **no se puede confirmar** desde GitHub que el archivo exista en Hostinger.

## Activación sin exponer claves

1. Entrar a la cuenta Brevo específica de **Chanak TrainUp Education, Inc.**, no Danais.
2. Crear o verificar las 3 listas y anotar los IDs reales que muestre Brevo.
3. En Hostinger File Manager, crear `public_html/_private/brevo-lead-lists.php` con contenido (sustituir por IDs reales):

```php
<?php
return [
  'microschool' => 101,
  'dual' => 102,
  'offcampus' => 103,
];
```

**Los 101/102/103 son ejemplos exclusivamente; no utilizarlos sin verificar.** El archivo es privado y está bloqueado por `.htaccess`. La API key de Brevo sigue en `/_private/brevo-key.php`, nunca en GitHub.

4. Verificar autorespuesta y destino con envíos de prueba consentimiento-correctos.
5. Revisar automatizaciones comerciales: consentimiento voluntario del usuario y no prometer suscripción por solicitar orientación.
6. Instalar tracker de Brevo solo con el ID oficial real y consentimiento apropiado (no hay ID disponible actualmente).

## Seguridad
La lista configurable solo se aplica a solicitudes web de `microschool`, `dual` u `offcampus` cuando **no** son solicitudes originadas en matrícula. Todas las rutas SIS y matrículas mantienen la configuración de siempre. Ante ausencia de IDs válidos, se conserva la lista histórica del programa.

La falta de acceso operativo a Brevo o a Hostinger NO se debe describir como despliegue o integración terminada.
