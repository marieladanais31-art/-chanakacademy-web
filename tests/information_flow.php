<?php
declare(strict_types=1);
require __DIR__.'/../_private/dossier-routing.php';
function check(bool $result,string $label): void {if(!$result)throw new RuntimeException($label);}
$cases=[
 [['necesidad'=>'dual','pais'=>'México','language'=>'en'],'dual','MX','en','dual-diploma-mx-en'],
 [['necesidad'=>'info','program'=>'dual_diploma','pais'=>'España'],'dual','ES','es','dual-diploma-es-es'],
 [['necesidad'=>'info','programa'=>'Off-Campus','country_code'=>'PA'],'offcampus','PA','es','off-campus-pa-es'],
 [['program'=>'alabama-tutoring','pais'=>'España'],'alabama_choose','US','es','alabama-choose-es'],
 [['necesidad'=>'florida_home_education','programa'=>'Florida HEIP K-5'],'florida_pep_ema','US','es','florida-heip-es'],
 [['necesidad'=>'florida_pep_ema','programa'=>'Homeschool'],'florida_pep_ema','US','es','florida-heip-es'],
 [['necesidad'=>'info','pais'=>'Panamá'],'general','PA','es','general-es'],
 [['necesidad'=>'diagnostico','pais'=>'Colombia'],'diagnostico','CO','es','diagnostico-co-es'],
 [['necesidad'=>'life_skills','pais'=>'MX'],'life_skills','MX','es','life-skills-es'],
 [['necesidad'=>'offcampus','pais'=>'Estats Units'],'offcampus','US','es','off-campus-us-es'],
 [['necesidad'=>'dual','country_code'=>'ZZ'],'dual','ZZ','es','dual-diploma-global-es'],
 [['programa_interes'=>'Florida PEP (Step Up · EMA)','pais'=>'Estados Unidos'],'florida_pep_ema','US','es','florida-heip-es'],
 [['necesidad'=>'microschool','pais'=>'ES','language'=>'es'],'microschool','ES','es','private'],
 [['necesidad'=>'microschool','pais'=>'Spain','language'=>'en','ruta_proyecto'=>'espana'],'microschool','ES','en','private'],
 [['necesidad'=>'microschool','pais'=>'ES','language'=>'en','ruta_proyecto'=>'dual_diploma_institucional'],'microschool','ES','en','chanak-dual-diploma-colegios-en'],
 [['necesidad'=>'microschool','pais'=>'Panamá, Panamá Oeste','language'=>'es'],'microschool','PA','es','chanak-alianzas-panama'],
 [['producto'=>'microschool','pais'=>'EE. UU. (Florida)','language'=>'es'],'microschool','US','es','chanak-microschools-united-states-es'],
 [['producto'=>'microschool','pais'=>'US','language'=>'en'],'microschool','US','en','chanak-microschools-united-states'],
 [['producto'=>'microschool','origen'=>'microschool_usa_founder_en','pais'=>'US','language'=>'en','ruta_proyecto'=>'estados_unidos'],'microschool','US','en','chanak-microschools-united-states'],
 [['producto'=>'microschool','origen'=>'microschool_usa_founder_es','pais'=>'US','language'=>'es','ruta_proyecto'=>'estados_unidos'],'microschool','US','es','chanak-microschools-united-states-es'],
 [['producto'=>'microschool','pais'=>'GLOBAL','language'=>'es'],'microschool','GLOBAL','es','chanak-microschools-es'],
 [['producto'=>'microschool','pais'=>'GLOBAL','language'=>'en'],'microschool','GLOBAL','en','chanak-microschools-en'],
 [['necesidad'=>'microschool','pais'=>'Panamá','ruta_proyecto'=>'dual_diploma_institucional'],'microschool','PA','es','chanak-dual-diploma-colegios-es'],
 [['necesidad'=>'microschool','pais'=>'US','language'=>'en','ruta_proyecto'=>'dual_diploma_institucional'],'microschool','US','en','chanak-dual-diploma-colegios-en'],

 [['producto'=>'microschool','pais'=>'Panama City, FL','language'=>'es'],'microschool','PANAMA CITY, FL','es','chanak-microschools-es'],
];
foreach($cases as [$data,$route,$country,$lang,$file]){
 $actual=chanak_resolve_route($data,'https://www.chanakacademy.org/');
 check($actual===$route,'route '.$file);
 $p=chanak_information_pack($actual,$data,'https://www.chanakacademy.org/','https://www.chanakacademy.org');
 check($p['country']===$country,'country '.$file);
 check($p['language']===$lang,'language '.$file);
 // Historical local PDFs and the new public official Drive PDFs both remain valid.
 $url=(string)$p['dossier'];
 $urlHost=(string)parse_url($url,PHP_URL_HOST);
 $urlPath=(string)parse_url($url,PHP_URL_PATH);
 if($file==='private'){
   check($url==='' && $p['initial']==='' && $p['delivery']==='email_attachment','Spain dossier has no public URL');
 } elseif($urlHost==='drive.google.com'){
   check((bool)preg_match('~^/file/d/[A-Za-z0-9_-]+/view$~',$urlPath),'verified public Drive PDF format '.$file);
 } else {
   check(str_ends_with($urlPath,$file.'.pdf'),'single local dossier '.$file);
   check(file_exists(__DIR__.'/..'.$urlPath),'local PDF exists '.$file);
 }
 check($p['fees']==='' && $p['complete']==='','no extra dossiers '.$file);
 $expectedRecipients = in_array($actual, ['alabama_choose', 'florida_pep_ema', 'classwallet', 'esa'], true)
   ? ['scholarships@chanakacademy.org']
   : match ($actual) { 'dual' => ['dualdiploma@chanakacademy.org'], 'microschool' => ['administration@chanakacademy.org'], default => ['offcampus@chanakacademy.org'] };
 check(chanak_route_recipients($actual)===$expectedRecipients,'single internal recipient '.$file);
}
check(chanak_resolve_route(['pais'=>'Panama'],'')==='general','country never implies Dual Diploma');
foreach(['microschool','embajador','mentor'] as $r){
 check(chanak_resolve_route(['necesidad'=>$r,'pais'=>'España'],'')===$r,'explicit route '.$r);
 check(chanak_route_recipients($r)===['administration@chanakacademy.org'],'recipient '.$r);
}
check(chanak_resolve_route(['producto'=>'microschool','origen'=>'kit-fundador'],'')==='microschool','producto microschool');
check(chanak_route_recipients('hub')===['administration@chanakacademy.org'],'alianzas directas con Chanak');
check(chanak_resolve_route(['necesidad'=>'offcampus','programa'=>'Off-Campus con mentoría'],'')==='offcampus','mentoría no es mentor');
check(chanak_resolve_route([], 'https://www.chanakacademy.org/dual-diploma/en/')==='dual','referer fallback');
echo count($cases)." contextual routing/dossier/recipient cases passed.\n";
