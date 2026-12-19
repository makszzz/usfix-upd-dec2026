<?php
// Read-only agent endpoints for the static USFix site.
// HTML pages are files. This script serves Markdown, MCP, and host-aware copies of discovery files.
declare(strict_types=1);

$host = strtolower($_SERVER['HTTP_HOST'] ?? 'usfixservices.com');
if (!preg_match('/\A[a-z0-9.-]+(?::[0-9]{1,5})?\z/', $host)) {
    http_response_code(400);
    exit('Invalid host');
}
$origin = 'https://' . $host;
$production = $host === 'usfixservices.com' || $host === 'www.usfixservices.com';
$path = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/';
$path = $path === '/' ? '/' : rtrim($path, '/');

header('X-Content-Type-Options: nosniff');
header('Referrer-Policy: strict-origin-when-cross-origin');
if (!$production) {
    header('X-Robots-Tag: noindex, nofollow');
}

function emitJson(array $value): void
{
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($value, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG | JSON_THROW_ON_ERROR);
}

function hostContent(string $text, string $origin): string
{
    return str_replace(
        ['https://usfixservices.com', 'https://handy-aquamarine-quail-37.hostingersite.com', '{{origin}}'],
        $origin,
        $text
    );
}

$tool = [
    'name' => 'appliance_diagnostic_fee',
    'description' => 'Look up the published USFix diagnostic fee: a flat $99 for every supported residential appliance, including luxury brands. Does not book a service or provide a final repair quote.',
    'inputSchema' => [
        'type' => 'object',
        'properties' => [
            'appliance' => ['type' => 'string', 'description' => 'Optional residential appliance type, such as refrigerator, washer, dryer, dishwasher, oven, range, or cooktop.'],
            'highEnd' => ['type' => 'boolean', 'description' => 'Optional. True for luxury brands such as Sub-Zero, Wolf, Viking, Thermador, GE Monogram, or Jenn-Air. The flat $99 fee applies regardless.'],
        ],
        'additionalProperties' => false,
    ],
    'annotations' => ['readOnlyHint' => true, 'destructiveHint' => false, 'idempotentHint' => true, 'openWorldHint' => false],
];

if (in_array($path, ['/llms.txt', '/robots.txt', '/sitemap.xml', '/.well-known/mcp/server-card.json', '/.well-known/usfix.json'], true)) {
    $type = match ($path) {
        '/sitemap.xml' => 'application/xml',
        '/.well-known/mcp/server-card.json', '/.well-known/usfix.json' => 'application/json',
        default => 'text/plain',
    };
    $file = __DIR__ . $path;
    if (!is_file($file)) {
        http_response_code(404);
        exit;
    }
    header('Content-Type: ' . $type . '; charset=utf-8');
    header('Cache-Control: no-cache');
    echo hostContent((string) file_get_contents($file), $origin);
    exit;
}

if ($path === '/mcp') {
    header('Cache-Control: no-store');
    if ($_SERVER['REQUEST_METHOD'] === 'GET' || $_SERVER['REQUEST_METHOD'] === 'DELETE') {
        http_response_code(405);
        header('Allow: POST');
        emitJson(['error' => 'Use POST for MCP JSON-RPC requests.']);
        exit;
    }
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        http_response_code(405);
        header('Allow: POST');
        exit;
    }
    if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 32768) {
        http_response_code(413);
        exit;
    }
    $requestOrigin = $_SERVER['HTTP_ORIGIN'] ?? null;
    if ($requestOrigin !== null && $requestOrigin !== $origin) {
        http_response_code(403);
        exit;
    }
    $request = json_decode((string) file_get_contents('php://input', false, null, 0, 32769), true);
    if (!is_array($request) || ($request['jsonrpc'] ?? '') !== '2.0' || !is_string($request['method'] ?? null)) {
        http_response_code(400);
        emitJson(['jsonrpc' => '2.0', 'id' => null, 'error' => ['code' => -32600, 'message' => 'Invalid Request']]);
        exit;
    }
    if (!array_key_exists('id', $request)) {
        http_response_code(202);
        exit;
    }
    $reply = ['jsonrpc' => '2.0', 'id' => $request['id']];
    $params = $request['params'] ?? [];
    $method = $request['method'];
    if ($method === 'initialize') {
        $requested = $params['protocolVersion'] ?? '';
        $reply['result'] = [
            'protocolVersion' => in_array($requested, ['2025-03-26', '2025-06-18', '2025-11-25'], true) ? $requested : '2025-06-18',
            'capabilities' => ['tools' => ['listChanged' => false]],
            'serverInfo' => ['name' => 'USFix Appliance Repair', 'version' => '2026-12-17'],
            'instructions' => 'Public diagnostic fee lookup only. The fee is a flat $99 for all supported residential appliances, including luxury brands, applied toward an approved repair. Contact USFix to confirm a repair quote or appointment.',
        ];
    } elseif ($method === 'ping') {
        $reply['result'] = new stdClass();
    } elseif ($method === 'tools/list') {
        $reply['result'] = ['tools' => [$tool]];
    } elseif ($method === 'tools/call') {
        $args = $params['arguments'] ?? [];
        $allowed = ['appliance', 'highEnd'];
        $valid = ($params['name'] ?? '') === $tool['name'] && is_array($args) && !array_diff(array_keys($args), $allowed)
            && (!isset($args['highEnd']) || is_bool($args['highEnd']))
            && (!isset($args['appliance']) || is_string($args['appliance']));
        if (!$valid) {
            $reply['error'] = ['code' => -32602, 'message' => 'Expected appliance_diagnostic_fee with optional string appliance and optional boolean highEnd.'];
        } else {
            $value = [
                'price' => 99,
                'priceCurrency' => 'USD',
                'appliesTo' => 'All supported residential appliances, including luxury brands such as Sub-Zero, Wolf, Viking, Thermador, GE Monogram, and Jenn-Air.',
                'note' => '$99 Diagnostic Fee — Applied Toward Your Approved Repair. Not the total repair price; the final price depends on diagnosis, parts, and labor.',
                'quoteUrl' => $origin . '/get-a-quote',
                'telephone' => '+13608360409',
            ];
            $reply['result'] = ['content' => [['type' => 'text', 'text' => json_encode($value, JSON_UNESCAPED_SLASHES)]], 'isError' => false];
        }
    } else {
        $reply['error'] = ['code' => -32601, 'message' => 'Method not found'];
    }
    emitJson($reply);
    exit;
}

$markdownRequested = ($_GET['format'] ?? '') === 'markdown';
if (!$markdownRequested) {
    foreach (explode(',', strtolower($_SERVER['HTTP_ACCEPT'] ?? '')) as $entry) {
        $parts = array_map('trim', explode(';', $entry));
        $mime = array_shift($parts);
        if ($mime === 'text/markdown') {
            $markdownRequested = true;
        }
    }
}
if ($markdownRequested) {
    $name = $path === '/' ? 'index.md' : ltrim($path, '/') . '.md';
    $file = __DIR__ . '/content/markdown/' . $name;
    if (!is_file($file)) {
        http_response_code(404);
        header('Content-Type: text/plain; charset=utf-8');
        echo "Not found\n";
        exit;
    }
    header('Content-Type: text/markdown; charset=utf-8');
    header('Vary: Accept');
    echo hostContent((string) file_get_contents($file), $origin);
    exit;
}

http_response_code(404);
header('Content-Type: text/html; charset=utf-8');
readfile(__DIR__ . '/404.html');
