import json
from collections import Counter
from decimal import Decimal, ROUND_HALF_UP
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill
from files import ROOT, write_csv

CATEGORIES = ('positive','negative','neutral')


def aggregate(rows):
    ids = set()
    counts = Counter()
    for key, label in rows:
        if not isinstance(key,str) or not key.strip() or key.strip() in ids:
            raise ValueError('Missing or duplicate ID')
        if label not in CATEGORIES:
            raise ValueError('Unexpected label')
        ids.add(key.strip())
        counts[label] += 1
    if not ids:
        raise ValueError('Empty source')
    result = {'total':len(ids)}
    for label in CATEGORIES:
        result[label] = counts[label]
        pct = Decimal(counts[label]*100)/len(ids)
        result[label+'_pct'] = float(pct.quantize(Decimal('0.1'),rounding=ROUND_HALF_UP))
    return result


def audit(expected, observed):
    for key, value in expected.items():
        claimed = observed.get(key)
        if key not in observed:
            yield key, value, None, 'missing'
        elif type(claimed) not in (float,int) or not Decimal(str(claimed)).is_finite():
            yield key, value, None, 'invalid'
        else:
            yield key, value, claimed, 'match' if value == claimed else 'mismatch'
    if set(observed)-set(expected):
        yield 'unrecognized_fields',0,len(set(observed)-set(expected)),'unexpected'


def export(rows):
    header = ['metric','source','report','status']
    write_csv('audit.csv',header,rows)
    book = Workbook()
    sheet = book.active
    sheet.title = 'Audit'
    sheet.append(header)
    for row in rows:
        sheet.append(row)
    sheet.freeze_panes = 'A2'
    sheet.auto_filter.ref = sheet.dimensions
    for column in 'ABCD':
        sheet.column_dimensions[column].width = 24
    for row in sheet:
        for cell in row:
            if cell.row == 1:
                cell.font = Font(bold=True,color='FFFFFF')
                cell.fill = PatternFill('solid',fgColor='22365C')
            elif row[-1].value != 'match':
                cell.fill = PatternFill('solid',fgColor='FFE3DA')
    book.save(ROOT/'results/audit.xlsx')


def main():
    book = load_workbook(ROOT/'data/source.xlsx',read_only=True)
    try:
        rows = book['reviews'].values
        if tuple(next(rows)) != ('review_id','sentiment'):
            raise ValueError('Unexpected columns')
        baseline = aggregate(rows)
    finally:
        book.close()
    report = json.loads((ROOT/'data/report.json').read_text(encoding='utf8'))
    checks = list(audit(baseline,report))
    export(checks)
    print(Counter(row[-1] for row in checks))


if __name__ == '__main__':
    main()
