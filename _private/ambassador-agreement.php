<?php

const CHANAK_AMBASSADOR_AGREEMENT_VERSION = '2026-12-v1';
const CHANAK_AMBASSADOR_AGREEMENTS = [
    'es' => '/assets/ambassadors/acuerdo-embajadores-2026-12-v1-es.pdf',
    'en' => '/assets/ambassadors/ambassador-agreement-2026-12-v1-en.pdf',
];

function chanak_ambassador_signature_error(array $data): ?string
{
    if (($data['version_acuerdo'] ?? null) !== CHANAK_AMBASSADOR_AGREEMENT_VERSION) {
        return 'agreement_version';
    }
    foreach (['declara_sin_fondos_estatales', 'acepta_terminos_y_divulgacion', 'consentimiento', 'acepta_firma_acuerdo'] as $field) {
        if (!in_array($data[$field] ?? null, ['si', 'on'], true)) {
            return 'agreement_consent';
        }
    }
    foreach (['nombre', 'firma_acuerdo', 'pais', 'ciudad', 'tipo_embajador', 'mensaje'] as $field) {
        $value = $data[$field] ?? null;
        if (!is_string($value) || trim($value) === '' || strlen($value) > ($field === 'mensaje' ? 4000 : 240)
            || strip_tags($value) !== $value || ($field !== 'mensaje' && preg_match('/[\r\n\t]/', $value))) {
            return 'agreement_fields';
        }
    }
    $normalize = static function (string $name): string {
        $name = preg_replace('/\s+/u', ' ', trim($name)) ?? '';
        return function_exists('mb_strtolower') ? mb_strtolower($name, 'UTF-8') : strtolower($name);
    };
    return $normalize($data['nombre']) !== $normalize($data['firma_acuerdo']) ? 'agreement_name' : null;
}

function chanak_store_ambassador_signature(array $receipt, string $directory): bool
{
    $line = json_encode($receipt, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    if ($line === false) {
        return false;
    }
    $line .= "\n";
    $path = $directory . '/ambassador-signatures.jsonl';
    return @file_put_contents($path, $line, FILE_APPEND | LOCK_EX) === strlen($line);
}
