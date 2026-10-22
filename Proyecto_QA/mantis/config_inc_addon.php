<?php
// Configuración adicional para el entorno local de QA (sin servidor de correo).
// Al desactivar el correo, Mantis permite fijar la contraseña directamente
// al crear/gestionar usuarios, en lugar de enviar un email de confirmación.

$g_enable_email_notification = OFF;   // no intentar enviar correos
$g_send_reset_password       = OFF;   // el admin fija la contraseña; el reset la deja en blanco

$g_window_title = 'Juice Shop - QA';
