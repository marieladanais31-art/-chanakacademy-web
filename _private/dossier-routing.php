<?php
declare(strict_types=1);

function chanak_normalize(string $value): string {
    return strtolower(strtr(trim($value), ['á'=>'a','é'=>'e','í'=>'i','ó'=>'o','ú'=>'u','ñ'=>'n','Á'=>'a','É'=>'e','Í'=>'i','Ó'=>'o','Ú'=>'u','Ñ'=>'n','_'=>'-']));
}
function chanak_route_from_value(string $value): string {
    $v=chanak_normalize($value);
    if (preg_match('/alabama|choose|al-choose/', $v)) return 'alabama_choose';
    if (preg_match('/florida-heip|florida.*(ema|pep|home|heip)|^florida$|^ema$|^pep$|stepup|fl-stepup/', $v)) return 'florida_pep_ema';
    if (preg_match('/classwallet|odyssey|scholarship|arizona|utah|wyoming|new-hampshire|south-carolina|arkansas|ufa|estf|efa|cw|ody|esa/', $v)) return 'classwallet';
    if (preg_match('/dual|adult/', $v)) return 'dual';
    if (preg_match('/off.?campus|homeschool|educacion en casa/', $v)) return 'offcampus';
    if (preg_match('/life.?skills/', $v)) return 'life_skills';
    if (preg_match('/diagnost|evaluacion|academic.assessment/', $v)) return 'diagnostico';
    if (preg_match('/hub|alianza|iglesia|rededucativa/', $v)) return 'hub';
    return '';
}
function chanak_resolve_route(array $data, string $referer): string {
    // 1º Hub selection wins (e.g. from /matricula/ or state landings)
    $hub = (string)($data['hub'] ?? $data['hub_id'] ?? '');
    $hubRoute = chanak_route_from_value($hub);
    if (in_array($hubRoute, ['florida_pep_ema','alabama_choose','classwallet'], true)) return $hubRoute;

    // 2º State selection wins over generic program names; country is never a program.
    $state = (string)($data['state_program'] ?? $data['programa_estatal'] ?? $data['state'] ?? '');
    $stateRoute=chanak_route_from_value($state);
    if (in_array($stateRoute,['florida_pep_ema','alabama_choose','classwallet'],true)) return $stateRoute;
    // 2b. Formularios de colaboración y de socios: solo por el valor EXACTO de 'necesidad' o 'producto'
    //     (no por coincidencia de texto, para no capturar «mentoría» de otros programas).
    $explicit=chanak_normalize((string)($data['necesidad'] ?? ''));
    if (in_array($explicit,['embajador','mentor','microschool'],true)) return $explicit;
    if (chanak_normalize((string)($data['producto'] ?? ''))==='microschool') return 'microschool';
    $need=chanak_route_from_value((string)($data['necesidad'] ?? ''));
    if (in_array($need,['florida_pep_ema','alabama_choose','classwallet'],true)) return $need;
    foreach (['program','programa','service','servicio','programa_ema','programa_interes','funding','funding_source'] as $key) {
        $route=chanak_route_from_value((string)($data[$key] ?? ''));
        if ($route !== '') return $route;
    }
    if ($need !== '') return $need;
    if (in_array(chanak_normalize((string)($data['necesidad'] ?? '')),['info','general','informacion general'],true)) return 'general';
    return chanak_route_from_value($referer) ?: 'general';
}
function chanak_route_recipients(string $route): array {
    if (in_array($route, ['florida_pep_ema', 'alabama_choose', 'classwallet', 'esa'], true)) {
        return ['scholarships@chanakacademy.org'];
    }
    if ($route === 'dual') return ['dualdiploma@chanakacademy.org'];
    // Alianzas institucionales: contratación directa con Chanak (sin intermediarios).
    if ($route === 'hub') return ['administration@chanakacademy.org'];
    // Alianzas Microschool, embajadores y mentores: buzón institucional.
    // Correo oficial del programa de Embajadores y de Mentores: administration@chanakacademy.org (decisión institucional).
    if (in_array($route, ['microschool', 'embajador', 'mentor'], true)) return ['administration@chanakacademy.org'];
    return ['offcampus@chanakacademy.org'];
}
function chanak_information_pack(string $route, array $data, string $referer, string $site): ?array {
    $catalog=json_decode((string)file_get_contents(__DIR__.'/../assets/dossiers/catalog.json'),true);
    $catalogRoute = $route;
    if (in_array($route, ['microschool', 'microschools'], true)) {
        $catalogRoute = chanak_normalize((string)($data['ruta_proyecto'] ?? '')) === 'dual-diploma-institucional'
            ? 'dual_institucional'
            : 'microschools';
    }
    $entry = $catalog['routes'][$catalogRoute] ?? null;
    if (!$entry) return null;
    $raw=(string)($data['language'] ?? $data['lang'] ?? $data['lang_pref'] ?? $data['preferred_language'] ?? $data['idioma_preferido'] ?? '');
    if (strpos(chanak_normalize($raw), 'en') === 0) {
        $language = 'en';
    } elseif (strpos(chanak_normalize($raw), 'es') === 0) {
        $language = 'es';
    } else {
        $language = ($raw === '' && strpos($referer, '/en/') !== false) ? 'en' : 'es';
    }
    $rawCountry=(string)($data['country_code'] ?? $data['pais'] ?? $data['country'] ?? $data['detected_country'] ?? '');
    $country=strtoupper(trim($rawCountry));
    $aliases=['espana'=>'ES','spain'=>'ES','espanya'=>'ES','espagne'=>'ES','mexico'=>'MX','panama'=>'PA','colombia'=>'CO','estados unidos'=>'US','united states'=>'US','usa'=>'US','etats-unis'=>'US','estats units'=>'US'];
    $country=$aliases[chanak_normalize($rawCountry)] ?? $country;
    if ($route === 'microschool' || $route === 'microschools') {
        // Accept the new country selector as well as previous free-text country fields.
        $projectCountry = chanak_normalize($rawCountry);
        if (preg_match('~^(espana|spain|espanya|espagne|es)(?:$|\s*[,(/;–-])~u', $projectCountry)) {
            $country = 'ES';
        } elseif (preg_match('~^(panama|pa)(?:$|\s*[,(/;–-])~u', $projectCountry)) {
            $country = 'PA';
        } elseif (preg_match('~^(estados unidos|united states(?: of america)?|usa|u\.s\.a\.|u\.s\.|ee\.\s*uu\.?|etats-unis|estats units|us)(?:$|\s*[,(/;–-])~u', $projectCountry)) {
            $country = 'US';
        }
    }
    if (in_array($route,['florida_pep_ema','alabama_choose','classwallet'],true)) $country='US';
    $country=isset($entry['countries'][$country]) ? $country : ($country ?: 'GLOBAL');
    if (($entry['countries'][$country]['delivery'] ?? '') === 'email_attachment') {
        return ['language'=>$language,'country'=>$country,'dossier'=>'','initial'=>'','fees'=>'','complete'=>'','delivery'=>'email_attachment'];
    }
    $path=$entry['single'][$language] ?? $entry['countries'][$country][$language] ?? $entry['countries']['GLOBAL'][$language] ?? null;
    if (!$path) return null;
    $url=preg_match('~^https://~i',(string)$path) ? (string)$path : rtrim($site,'/').$path;
    // Select one dossier. Compatibility keys carry no extra documents.
    return ['language'=>$language,'country'=>$country,'dossier'=>$url,'initial'=>$url,'fees'=>'','complete'=>''];
}
