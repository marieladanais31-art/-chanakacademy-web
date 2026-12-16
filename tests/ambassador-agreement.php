<?php
require_once __DIR__ . '/../_private/ambassador-agreement.php';

function check_agreement(bool $valid, string $test): void
{
    if (!$valid) {
        fwrite(STDERR, "FAIL: $test\n");
        exit(1);
    }
}

$fields = [
    'version_acuerdo' => CHANAK_AMBASSADOR_AGREEMENT_VERSION,
    'nombre' => 'Test Applicant',
    'firma_acuerdo' => 'test  applicant',
    'pais' => 'Colombia',
    'ciudad' => 'Bogotá',
    'tipo_embajador' => 'Educator',
    'mensaje' => "Sample test\nsecond line",
    'declara_sin_fondos_estatales' => 'si',
    'acepta_terminos_y_divulgacion' => 'si',
    'acepta_firma_acuerdo' => 'si',
    'consentimiento' => 'si',
];
check_agreement(chanak_ambassador_signature_error($fields) === null, 'valid signature');
check_agreement(chanak_ambassador_signature_error(array_replace($fields, ['version_acuerdo' => 'old'])) === 'agreement_version', 'outdated agreement');
check_agreement(chanak_ambassador_signature_error(array_replace($fields, ['declara_sin_fondos_estatales' => 'no'])) === 'agreement_consent', 'funded applicants are ineligible');
check_agreement(chanak_ambassador_signature_error(array_replace($fields, ['acepta_firma_acuerdo' => false])) === 'agreement_consent', 'missing signature consent');
check_agreement(chanak_ambassador_signature_error(array_replace($fields, ['firma_acuerdo' => ['Test Applicant']])) === 'agreement_fields', 'signature must be text');
check_agreement(chanak_ambassador_signature_error(array_replace($fields, ['firma_acuerdo' => 'Test Someone'])) === 'agreement_name', 'different signer name');

foreach (CHANAK_AMBASSADOR_AGREEMENTS as $locale => $url) {
    $landing = $locale === 'en' ? '/en/join/ambassadors/index.html' : '/unete/embajadores/index.html';
    $page = file_get_contents(__DIR__ . '/..' . $landing);
    $pdf = file_get_contents(__DIR__ . '/..' . $url);
    check_agreement(strpos($pdf, '%PDF-') === 0, 'downloadable PDF is present ' . $locale);
    check_agreement(strpos($page, $url) !== false, 'public landing uses the versioned agreement ' . $locale);
    check_agreement(strpos($page, 'value="' . CHANAK_AMBASSADOR_AGREEMENT_VERSION . '"') !== false, 'matching signature version ' . $locale);
}
$folder = sys_get_temp_dir() . '/chanak-agreement-' . bin2hex(random_bytes(6));
mkdir($folder, 0700);
try {
    $receipt = ['reference' => 'AMB-TEST', 'signature' => 'Test Applicant'];
    check_agreement(chanak_store_ambassador_signature($receipt, $folder), 'save receipt');
    check_agreement(json_decode(trim(file_get_contents($folder . '/ambassador-signatures.jsonl')), true) === $receipt, 'read receipt');
    check_agreement(!chanak_store_ambassador_signature($receipt, $folder . '/missing'), 'reject failed storage');
} finally {
    if (is_file($folder . '/ambassador-signatures.jsonl')) {
        unlink($folder . '/ambassador-signatures.jsonl');
    }
    rmdir($folder);
}
echo "Ambassador agreement tests passed.\n";
