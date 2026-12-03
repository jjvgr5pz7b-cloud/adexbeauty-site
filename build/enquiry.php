<?php
declare(strict_types=1);

// Only the production profile publishes this endpoint. No mailbox password is needed.
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, private');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');

function reply(int $status, array $data): void {
    http_response_code($status);
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function input(string $key, int $max, bool $required = true, bool $multiline = false): string {
    $value = $_POST[$key] ?? '';
    if (!is_string($value) || !preg_match('//u', $value)) {
        reply(422, ['ok' => false, 'error' => 'validation']);
    }
    $value = trim(str_replace(["\r\n", "\r"], "\n", $value));
    $length = function_exists('mb_strlen') ? mb_strlen($value, 'UTF-8') : strlen($value);
    if (($required && $value === '') || $length > $max ||
        preg_match($multiline ? '/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/' : '/[\x00-\x1F\x7F]/', $value)) {
        reply(422, ['ok' => false, 'error' => 'validation']);
    }
    return $value;
}

$method = $_SERVER['REQUEST_METHOD'] ?? '';
if (!in_array($method, ['GET', 'POST'], true)) {
    header('Allow: GET, POST');
    reply(405, ['ok' => false, 'error' => 'method']);
}
if (($_SERVER['HTTP_SEC_FETCH_SITE'] ?? '') === 'cross-site') {
    reply(403, ['ok' => false, 'error' => 'origin']);
}
if (isset($_SERVER['HTTP_ORIGIN']) && $_SERVER['HTTP_ORIGIN'] !== 'https://www.adexbeauty.com') {
    reply(403, ['ok' => false, 'error' => 'origin']);
}
if ($method === 'POST' && (int)($_SERVER['CONTENT_LENGTH'] ?? 0) > 32768) {
    reply(413, ['ok' => false, 'error' => 'size']);
}

session_name('ADEX_ENQUIRY');
session_set_cookie_params([
    'lifetime' => 0, 'path' => '/api/', 'secure' => true,
    'httponly' => true, 'samesite' => 'Lax',
]);
ini_set('session.use_strict_mode', '1');
if (!session_start()) {
    reply(503, ['ok' => false, 'error' => 'unavailable']);
}

if ($method === 'GET') {
    if (empty($_SESSION['csrf']) || time() - ($_SESSION['created'] ?? 0) > 7200) {
        $_SESSION['csrf'] = bin2hex(random_bytes(32));
        $_SESSION['created'] = time();
    }
    reply(200, ['ok' => true, 'token' => $_SESSION['csrf']]);
}

$csrf = $_POST['csrf'] ?? '';
if (!is_string($csrf) || empty($_SESSION['csrf']) || !hash_equals($_SESSION['csrf'], $csrf) ||
    time() - ($_SESSION['created'] ?? 0) > 7200) {
    reply(403, ['ok' => false, 'error' => 'token']);
}
if (($_POST['website'] ?? '') !== '' || !empty($_FILES)) {
    reply(422, ['ok' => false, 'error' => 'validation']);
}

$name = input('name', 120);
$company = input('company', 160);
$email = input('email', 254);
$category = input('category', 20, false);
$message = input('message', 6000, true, true);
$lang = input('lang', 2);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || !in_array($lang, ['en', 'pl'], true)) {
    reply(422, ['ok' => false, 'error' => 'validation']);
}
$categories = [
    '' => 'Not specified / Nie podano', 'sheet' => 'Sheet masks / Maski w płachcie',
    'eye' => 'Hydrogel eye patches / Hydrożelowe płatki pod oczy',
    'foot' => 'Foot masks / Maski do stóp', 'hand' => 'Hand masks / Maski do dłoni',
    'body' => 'Body care / Pielęgnacja ciała', 'other' => 'Other / Inny produkt',
];
if (!array_key_exists($category, $categories)) {
    reply(422, ['ok' => false, 'error' => 'validation']);
}
$fingerprint = hash('sha256', json_encode([$name, $company, $email, $category, $message, $lang]));
// A retry after a lost response must not send the same enquiry twice.
if (isset($_SESSION['sent'][$fingerprint])) {
    reply(202, ['ok' => true, 'reference' => $_SESSION['sent'][$fingerprint]]);
}

// A single bounded state file outside the web root; no message text or raw IPs.
$statePath = rtrim(sys_get_temp_dir(), DIRECTORY_SEPARATOR) . '/adex-enquiry-' .
    substr(hash('sha256', __DIR__), 0, 20) . '.json';
$stateFile = @fopen($statePath, 'c+');
if (!$stateFile || !flock($stateFile, LOCK_EX)) {
    reply(503, ['ok' => false, 'error' => 'unavailable']);
}
@chmod($statePath, 0600);
$rawState = stream_get_contents($stateFile);
$state = $rawState === '' ? ['salt' => bin2hex(random_bytes(32)), 'events' => []] : json_decode($rawState, true);
if (!is_array($state) || !isset($state['salt'], $state['events']) || !is_array($state['events'])) {
    reply(503, ['ok' => false, 'error' => 'unavailable']);
}
$now = time();
$state['events'] = array_values(array_filter($state['events'], static fn($e) => $e['time'] > $now - 3600));
$ipHash = hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? 'unknown', $state['salt']);
$ipEvents = array_filter($state['events'], static fn($e) => $e['ip'] === $ipHash);
if (count($ipEvents) >= 5 || count($state['events']) >= 50) {
    header('Retry-After: 3600');
    reply(429, ['ok' => false, 'error' => 'rate']);
}

$reference = 'ADEX-' . gmdate('Ymd-His') . '-' . strtoupper(bin2hex(random_bytes(3)));
$subject = ($lang === 'pl' ? 'Zapytanie ze strony ADEX' : 'ADEX website enquiry') . ' [' . $reference . ']';
$body = "Zapytanie ze strony / Website enquiry\nReference: $reference\nLanguage: $lang\n\n" .
    "Name / Imię i nazwisko: $name\nCompany / Firma: $company\nE-mail: $email\n" .
    'Category / Kategoria: ' . $categories[$category] . "\n\nProject / Projekt:\n$message\n\n" .
    "Odpowiedz na tę wiadomość, aby skontaktować się z nadawcą.\nReply to this message to contact the sender.\n";
$headers = [
    'From' => 'ADEX website <kontakt@adexbeauty.com>',
    'Reply-To' => $email,
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding' => 'quoted-printable',
    'Message-ID' => '<' . strtolower($reference) . '@www.adexbeauty.com>',
    'X-ADEX-Enquiry-ID' => $reference,
];
$sent = @mail('kontakt@adexbeauty.com', $subject, quoted_printable_encode($body), $headers, '-fkontakt@adexbeauty.com');
if (!$sent) {
    error_log('ADEX enquiry mail handoff failed: ' . $reference);
    reply(503, ['ok' => false, 'error' => 'delivery']);
}
$state['events'][] = ['time' => $now, 'ip' => $ipHash];
rewind($stateFile);
ftruncate($stateFile, 0);
fwrite($stateFile, json_encode($state));
fflush($stateFile);
flock($stateFile, LOCK_UN);
fclose($stateFile);
$_SESSION['sent'][$fingerprint] = $reference;
// Bound session storage as well as the per-hour mail queue.
$_SESSION['sent'] = array_slice($_SESSION['sent'], -10, null, true);
reply(202, ['ok' => true, 'reference' => $reference]);
