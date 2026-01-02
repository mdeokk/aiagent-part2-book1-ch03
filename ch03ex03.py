import matplotlib.pyplot as plt

# 예시 데이터
hours = [9, 12, 15, 18, 21]
views = [120, 340, 560, 430, 290]

# 그래프 생성
plt.plot(hours, views)

# 제목과 축 설정
plt.title("시간대별 기사 조회 수")
plt.xlabel("시간")
plt.ylabel("조회 수")

# 그래프 출력
plt.show()
