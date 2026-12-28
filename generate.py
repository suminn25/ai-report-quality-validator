from openpyxl import Workbook
from random import Random
from files import ROOT


def main():
    book = Workbook()
    sheet = book.active
    sheet.title = 'reviews'
    sheet.append(['review_id','sentiment'])
    labels = ['positive']*65 + ['negative']*25 + ['neutral']*10
    Random(28).shuffle(labels)
    for i, label in enumerate(labels,1):
        sheet.append([f'R{i:03}',label])
    book.save(ROOT/'data/source.xlsx')


if __name__ == '__main__':
    main()
