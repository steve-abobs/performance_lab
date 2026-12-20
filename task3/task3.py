import json
import sys


def fill_results(tests, results):
    for test in tests:
        if 'value' in test and test['id'] in results:
            test['value'] = results[test['id']]
        if 'values' in test:
            fill_results(test['values'], results)


def main(values_path, tests_path, report_path):
    with open(values_path, encoding='utf-8-sig') as file:
        values = json.load(file)['values']
    results = {item['id']: item['value'] for item in values}

    with open(tests_path, encoding='utf-8-sig') as file:
        report = json.load(file)
    fill_results(report['tests'], results)

    with open(report_path, 'w', encoding='utf-8') as file:
        json.dump(report, file, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main(*sys.argv[1:])
