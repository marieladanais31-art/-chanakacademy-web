# Prompt para ChatGPT: comprobar y activar Brevo para Microschool USA

Contexto: la web (repo `-chanakacademy-web`) envía los formularios a `/enviar-formulario.php`, que ya guarda la solicitud, manda autorespuesta e integra Brevo con la clave privada `/_private/brevo-key.php`. La clave de Brevo conectada a Claude por Zapier responde «API Key is not enabled», así que Claude NO ha podido verificar listas. Eso lo comprueba ChatGPT con acceso a Brevo y Hostinger.

Tarea (no cambies precios ni textos comerciales, no toques TrainUp):
1. En la cuenta Brevo de Chanak TrainUp Education, Inc., comprueba que existe una lista para microschools (hoy el código usa la lista general ID 6) y crea `Leads_Web_Microschools_USA` si no existe. Anota los IDs reales.
2. En Hostinger, confirma que existen `/_private/brevo-key.php` y `/_private/brevo-lead-lists.php` (ver `docs/BREVO-LISTAS-CHANAK-ACTIVACION.md`) con IDs reales, no con los ejemplos 101/102/103.
3. Los formularios de `/microschools/usa/` y `/microschools/usa/es/` envían `producto=microschool`, `pais=US`, `origen=microschool_usa_founder_en|es`. Comprueba que ese origen entra en la lista de Microschools USA y que la autorespuesta sale en el idioma correcto.
4. Haz una prueba con un correo de pruebas propio, nunca con datos de familias ni de menores, y confirma recepción interna en administration@chanakacademy.org y alta en Brevo.
5. Devuelve: IDs de lista, estado de las claves, resultado de la prueba y cualquier cambio de código propuesto (en PR, sin publicar).

Regla: las cuotas institucionales de Microschool no se publican nunca en línea.
