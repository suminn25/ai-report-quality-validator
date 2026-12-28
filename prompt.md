각 행을 하나의 리뷰로 센다. review_id가 중복되거나 sentiment가 positive, negative, neutral 이외이면 중단한다.
전체 건수 total과 각 유형 건수를 집계한다. 비중은 전체 건수를 분모로 100을 곱하고 소수점 둘째 자리에서 반올림한다.
total, positive, negative, neutral, positive_pct, negative_pct, neutral_pct만 포함한 JSON 객체를 반환한다.
숫자를 따옴표로 감싸거나 단위를 붙이지 않는다. 입력에 없는 값은 추측하지 않는다.
