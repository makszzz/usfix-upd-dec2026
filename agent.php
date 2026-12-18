<?php
// Public representations for the existing static application; no database or sessions.
declare(strict_types=1);
$host = strtolower($_SERVER['HTTP_HOST'] ?? 'usfixservices.com');
if (!preg_match('/\A[a-z0-9.-]+(?::[0-9]{1,5})?\z/', $host)) {
    http_response_code(400); exit('Invalid host');
}
$origin = 'https://' . $host;
$path = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/';
$path = $path === '/' ? '/' : rtrim($path, '/');
$pages = json_decode(file_get_contents(__DIR__ . '/agent-pages/pages.json'), true, 512, JSON_THROW_ON_ERROR);
function emitJson(array $value): void {
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($value, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG | JSON_THROW_ON_ERROR);
}
function hostContent(string $text, string $origin): string {
    return str_replace(['https://usfixservices.com', '{{origin}}'], $origin, $text);
}
$tool = [
    'name' => 'appliance_diagnostic_fee',
    'description' => 'Look up the published USFix diagnostic fee. Does not book a service or provide a final repair quote.',
    'inputSchema' => ['type' => 'object', 'properties' => ['highEnd' => ['type' => 'boolean', 'description' => 'True for high-end appliances such as Sub-Zero.']], 'additionalProperties' => false],
    'annotations' => ['readOnlyHint' => true, 'destructiveHint' => false, 'idempotentHint' => true, 'openWorldHint' => false]
];
header('X-Content-Type-Options: nosniff');
// Host-aware discovery documents are backed by actual files, never the SPA.
if ($path === '/llms.txt' || $path === '/robots.txt' || $path === '/sitemap.xml' || $path === '/.well-known/mcp/server-card.json') {
    $type = match ($path) {
        '/sitemap.xml' => 'application/xml',
        '/.well-known/mcp/server-card.json' => 'application/json',
        default => 'text/plain'
    };
    header('Content-Type: ' . $type . '; charset=utf-8');
    header('Cache-Control: no-cache');
    $content = file_get_contents(__DIR__ . $path);
    echo str_replace(['https://usfixservices.com', 'https://handy-aquamarine-quail-37.hostingersite.com'], $origin, $content);
    exit;
}
if ($path === '/mcp') {
    header('Cache-Control: no-store');
    // Stateless, read-only MCP Streamable HTTP JSON responses.
    if ($_SERVER['REQUEST_METHOD'] === 'GET' || $_SERVER['REQUEST_METHOD'] === 'DELETE') {
        http_response_code(405); header('Allow: POST'); emitJson(['error' => 'Use POST for MCP JSON-RPC requests.']); exit;
    }
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); header('Allow: POST'); exit; }
    if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > 32768) { http_response_code(413); exit; }
    $requestOrigin = $_SERVER['HTTP_ORIGIN'] ?? null;
    if ($requestOrigin !== null && $requestOrigin !== $origin) { http_response_code(403); exit; }
    $request = json_decode(file_get_contents('php://input', false, null, 0, 32769), true);
    if (!is_array($request) || ($request['jsonrpc'] ?? '') !== '2.0' || !is_string($request['method'] ?? null)) {
        http_response_code(400); emitJson(['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32600, 'message' => 'Invalid Request']]); exit;
    }
    $method = $request['method'];
    if (!array_key_exists('id', $request)) { http_response_code(202); exit; }
    $reply = ['jsonrpc' => '2.0', 'id' => $request['id']];
    $params = $request['params'] ?? [];
    if ($method === 'initialize') {
        $requested = $params['protocolVersion'] ?? '';
        $reply['result'] = ['protocolVersion' => in_array($requested, ['2025-03-26', '2025-06-18', '2025-11-25'], true) ? $requested : '2025-06-18', 'capabilities' => ['tools' => ['listChanged' => false]], 'serverInfo' => ['name' => 'USFix Appliance Repair', 'version' => '1.0.0'], 'instructions' => 'Public diagnostic fee lookup only. Contact USFix to confirm a repair quote or appointment.'];
    } elseif ($method === 'ping') {
        $reply['result'] = new stdClass();
    } elseif ($method === 'tools/list') {
        $reply['result'] = ['tools' => [$tool]];
    } elseif ($method === 'tools/call') {
        $args = $params['arguments'] ?? [];
        if (($params['name'] ?? '') !== $tool['name'] || !is_array($args) || array_diff(array_keys($args), ['highEnd']) || (isset($args['highEnd']) && !is_bool($args['highEnd']))) {
            $reply['error'] = ['code' => -32602, 'message' => 'Expected appliance_diagnostic_fee with optional boolean highEnd.'];
        } else {
            $value = ['price' => !empty($args['highEnd']) ? 120 : 99, 'priceCurrency' => 'USD', 'note' => 'Diagnostic fee applied toward an approved repair. Final price depends on diagnosis, parts and labor.', 'quoteUrl' => $origin . '/get-a-quote', 'telephone' => '+13608360409'];
            $reply['result'] = ['content' => [['type' => 'text', 'text' => json_encode($value, JSON_UNESCAPED_SLASHES)]], 'isError' => false];
        }
    } else {
        $reply['error'] = ['code' => -32601, 'message' => 'Method not found'];
    }
    emitJson($reply); exit;
}
if ($path === '/index.html' || $path === '/index.php' || $path === '/agent.php') $path = '/';
$missing = !isset($pages[$path]) || $path === '/404';
if ($missing) { http_response_code(404); $page = $pages['/404']; }
else $page = $pages[$path];
header('Vary: Accept');
header('Cache-Control: no-cache');
header('Link: </llms.txt>; rel="describedby"; type="text/plain", <' . $path . '?format=markdown>; rel="alternate"; type="text/markdown"');
// Honour explicit format links and the relative quality of Markdown vs HTML.
$markdown = ($_GET['format'] ?? '') === 'markdown';
$quality = ['text/markdown' => 0.0, 'text/html' => 0.0];
foreach (explode(',', strtolower($_SERVER['HTTP_ACCEPT'] ?? '')) as $entry) {
    $parts = array_map('trim', explode(';', $entry)); $mime = array_shift($parts); $q = 1.0;
    foreach ($parts as $part) if (str_starts_with($part, 'q=')) $q = (float)substr($part, 2);
    if (array_key_exists($mime, $quality)) $quality[$mime] = $q;
}
$markdown = $markdown || ($quality['text/markdown'] > 0 && $quality['text/markdown'] >= $quality['text/html']);
if ($markdown) {
    header('Content-Type: text/markdown; charset=utf-8');
    echo hostContent($page['markdown'], $origin); exit;
}
header('Content-Type: text/html; charset=utf-8');
$html = file_get_contents(__DIR__ . '/index.html');
$html = hostContent($html, $origin);
$escape = static fn(string $s): string => htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
$html = preg_replace('/<title>.*?<\/title>/s', '<title>' . $escape($page['title']) . ' | USFix</title>', $html, 1);
$html = preg_replace('/(<link rel="canonical" href=")[^"]*("\s*\/>)/', '$1' . $escape($origin . $path) . '$2', $html, 1);
$html = preg_replace('/(<meta property="og:url" content=")[^"]*("\s*\/>)/', '$1' . $escape($origin . $path) . '$2', $html, 1);
$description = $page['title'] . '. USFix Appliance Repair in Vancouver, WA and Clark County. Call (360) 836-0409 or request an appliance repair quote.';
$html = preg_replace('/(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*("\s*\/>)/', '$1' . $escape($description) . '$2', $html);
$html = preg_replace('/(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*("\s*\/>)/', '$1' . $escape($page['title']) . '$2', $html);
$content = hostContent(file_get_contents(__DIR__ . '/agent-pages/' . $page['file']), $origin);
$html = preg_replace_callback('/<!--agent-content-start-->.*?<!--agent-content-end-->/s', static fn() => $content, $html, 1);
$html = str_replace('<div id="root">', '<div id="root" data-server-rendered="true">', $html);
// New information pages are static; do not mount the SPA's not-found component over them.
if ($page['custom']) {
    $html = str_replace('<script type="module" crossorigin src="/assets/index-DvfLhOt1.js"></script>', '', $html);
    $html = str_replace('id="root" data-server-rendered="true"', 'id="root" class="agent-static-page" data-server-rendered="true"', $html);
    $html = str_replace('<body>', '<body class="agent-static-body">', $html);
}
$businessId = $origin . '/#business';
$graph = [
    ['@type' => 'WebSite', '@id' => $origin . '/#website', 'name' => 'USFix Appliance Repair', 'url' => $origin . '/'],
    ['@type' => $path === '/contact' ? 'ContactPage' : ($path === '/about-us' ? 'AboutPage' : 'WebPage'), '@id' => $origin . $path . '#webpage', 'url' => $origin . $path, 'name' => $page['title'], 'isPartOf' => ['@id' => $origin . '/#website'], 'about' => ['@id' => $businessId]],
    ['@type' => 'BreadcrumbList', 'itemListElement' => $path === '/' ? [['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => $origin . '/']] : [['@type' => 'ListItem', 'position' => 1, 'name' => 'Home', 'item' => $origin . '/'], ['@type' => 'ListItem', 'position' => 2, 'name' => $page['title'], 'item' => $origin . $path]]]
];
if (!$missing) {
    foreach (['refrigerator', 'washer', 'dryer', 'dishwasher', 'oven', 'stove-range', 'sub-zero-refrigerator'] as $service) {
        $slug = '/' . $service . '-repair-vancouver-wa';
        if ($path !== '/' && $path !== $slug) continue;
        $graph[] = ['@type' => 'Service', '@id' => $origin . $slug . '#service', 'name' => ucwords(str_replace('-', ' ', $service)) . ' Repair', 'serviceType' => 'Appliance repair', 'url' => $origin . $slug, 'provider' => ['@id' => $businessId], 'areaServed' => ['@type' => 'Place', 'name' => 'Vancouver, WA and Clark County']];
    }
    if (in_array($path, ['/', '/pricing', '/appliance-repair-cost-vancouver-wa'], true)) {
        foreach (['Standard appliance diagnostic service' => 99, 'High-end appliance diagnostic service' => 120] as $name => $price) {
            $graph[] = ['@type' => 'Offer', 'name' => $name, 'price' => $price, 'priceCurrency' => 'USD', 'url' => $origin . '/pricing', 'seller' => ['@id' => $businessId], 'description' => 'Diagnostic fee applied toward an approved repair; not the total repair price.', 'itemOffered' => ['@type' => 'Service', 'name' => $name], 'priceSpecification' => ['@type' => 'PriceSpecification', 'price' => $price, 'priceCurrency' => 'USD']];
        }
    }
}
$schema = json_encode(['@context' => 'https://schema.org', '@graph' => $graph], JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP | JSON_THROW_ON_ERROR);
$html = str_replace('</head>', '<link rel="alternate" type="text/markdown" href="' . $escape($path . '?format=markdown') . '"><link rel="stylesheet" href="/assets/agent-readiness.css?v=2"><script type="application/ld+json">' . $schema . '</script><script defer src="/assets/agent-readiness.js"></script></head>', $html);
echo $html;
