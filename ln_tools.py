#!/usr/bin/env python3

import json
import os
import datetime
from lndynamicapi.lndynamic import LNDynamic

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json')


def load_config():
    if not os.path.isfile(CONFIG_PATH):
        raise SystemExit(
            'Config file not found: {}\n'
            'Copy config.sample.json to config.json and add your API credentials.'.format(CONFIG_PATH)
        )
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)


def main():
    config = load_config()
    api_id = config['api_id']
    api_key = config['api_key']
    snapshots = config.get('snapshots', [])

    client = LNDynamic(api_id, api_key)
    date = datetime.datetime.now().strftime('%Y-%m-%d')

    for entry in snapshots:
        name = entry['name']
        vm_id = entry['vm_id']
        label = "{}: {}".format(name, date)
        params = {'name': label, 'vm_id': vm_id}
        print(client.request('vm', 'snapshot', params))


if __name__ == '__main__':
    main()
