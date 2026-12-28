# AI 보고서 수치와 Excel 원본 대조

Excel 리뷰 집계와 JSON 보고서의 건수·비율·필수 항목을 비교하고 오류를 Excel로 표시합니다.

![AI 보고서 수치와 Excel 원본 대조 합성 예시](results/overview.png)

**전체 100건도 맞고 비율 합계도 100%인데 보고서가 틀릴 수 있을까?** [예시 보고서](data/report.json)는 긍정 65건을 68건으로, 중립 10건을 7건으로 바꾸었습니다. 총합은 유지되지만 유형별 건수와 비율 4개가 틀립니다.

[검증 결과](results/audit.csv)와 [필터가 있는 Excel 검수표](results/audit.xlsx)를 제공합니다. [원본](data/source.xlsx)은 합성 자료이며 reviews 시트에 review_id와 sentiment를 둡니다. 중복 ID, 빈 자료, 미등록 레이블은 집계 전에 차단합니다. 비율은 백분율 소수 첫째 자리까지 사사오입합니다.

[보고서 작성 지시문](prompt.md)을 참고해 같은 구조의 JSON을 만들 수 있습니다. 기본 실험은 의도적으로 오류를 넣은 파일로 실행합니다. 자유 형식 PDF나 서술 문장에서 수치를 자동 추출하지 않습니다.

## 실행 및 테스트

Python 3.12에서 각 저장소의 최상위 폴더를 열고 실행합니다. 가상환경 사용을 권장합니다.

~~~bash
python -m pip install -r requirements.txt
python demo.py
python -m unittest discover -s tests -v
~~~

실행에 필요한 합성 입력이 포함되어 있습니다. python generate.py는 예시 입력을 새로 생성하며 같은 이름의 파일을 덮어씁니다. [그림](plot.py)을 갱신하려면 기본 실행 후 아래 명령을 사용합니다.

~~~bash
python -m pip install matplotlib==3.10.8
python plot.py
~~~

[분석 코드](demo.py) · [입력 자료](data/) · [결과](results/) · [테스트](tests/)

## 출처 및 한계

이 저장소는 AI의 도움으로 새로 작성한 학습용 공개 데모입니다. 모든 데이터는 합성했으며 예시 결과는 이 입력에만 해당합니다. 실무 원본, 실제 고객 기록, 비공개 과제 자료는 포함하지 않았습니다.
