<?php
require_once('lndynamicapi/lndynamic.php');

$config_path = __DIR__ . '/config.json';
if (!is_file($config_path)) {
    fwrite(STDERR, "Config file not found: $config_path\n");
    fwrite(STDERR, "Copy config.sample.json to config.json and add your API credentials.\n");
    exit(1);
}

$config = json_decode(file_get_contents($config_path), true);
$api_id = $config['api_id'];
$api_key = $config['api_key'];

$api = new LNDynamic($api_id, $api_key);
print_r($api->request('vm', 'list'));
