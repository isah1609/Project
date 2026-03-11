import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches

# 1. 영역 그리기 함수
def add_zone(coords, color='red'):
    coords = np.array(coords)
    center = np.mean(coords, axis=0)
    angles = np.arctan2(coords[:, 1] - center[1], coords[:, 0] - center[0])
    sorted_coords = coords[np.argsort(angles)]
    zone = patches.Polygon(sorted_coords, closed=True, linewidth=2,
                           edgecolor=color, facecolor=color, alpha=0.3, zorder=20)
    ax.add_patch(zone)

# 2. 그래프 설정
fig = plt.figure(figsize=(10, 10), facecolor='#222222')
ax = plt.gca()
ax.set_facecolor('#333333')

ticks = np.arange(-10, 11, 1)
plt.xticks(ticks)
plt.yticks(ticks)
plt.grid(True, which='both', linestyle='--', linewidth=0.5, color='white', alpha=0.3)
plt.xlim(-10, 10)
plt.ylim(-10, 10)
ax.tick_params(axis='both', colors='white')

# --- 도로 구조 (폭 2, 범위 8까지) ---
# 중앙선 (오렌지)
plt.plot([0, 0], [4, 8], color='orange', lw=2)
plt.plot([4, 8], [0, 0], color='orange', lw=2)
plt.plot([0, 0], [-4, -8], color='orange', lw=2)
plt.plot([-4, -8], [0, 0], color='orange', lw=2)

# 바깥쪽 실선 (흰색)
lines = [[(4,4),(4,8)], [(4,8),(4,4)], [(-4,-4),(4,-8)], [(-4,-8),(-4,-4)],
         [(4,8),(4,4)], [(4,4),(8,4)], [(-4,-8),(-4,-4)], [(-8, -4), (-4, -4)]] # 단순화 시각화
plt.plot([4, 4], [4, 8], color='white', lw=2); plt.plot([4, 8], [4, 4], color='white', lw=2)
plt.plot([-4, -4], [4, 8], color='white', lw=2); plt.plot([-8, -4], [4, 4], color='white', lw=2)
plt.plot([4, 4], [-8, -4], color='white', lw=2); plt.plot([4, 8], [-4, -4], color='white', lw=2)
plt.plot([-8, -4], [-4, -4], color='white', lw=2); plt.plot([-4, -4], [-8, -4], color='white', lw=2)

# 차선 점선 (중앙 2 지점)
plt.plot([4, 8], [2, 2], color='white', lw=2, ls='--'); plt.plot([4, 8], [-2, -2], color='white', lw=2, ls='--')
plt.plot([-8, -4], [2, 2], color='white', lw=2, ls='--'); plt.plot([-8, -4], [-2, -2], color='white', lw=2, ls='--')
plt.plot([2, 2], [4, 8], color='white', lw=2, ls='--'); plt.plot([-2, -2], [4, 8], color='white', lw=2, ls='--')
plt.plot([2, 2], [-8, -4], color='white', lw=2, ls='--'); plt.plot([-2, -2], [-8, -4], color='white', lw=2, ls='--')

# --- 16개 경로 데이터 (범위 8까지) ---
path_data = {}
steps = 20
t_rot = np.linspace(0, np.pi/2, steps)

# 1. 직진 (범위 -8 ~ 8)
path_data['S_to_N_in'] = {'x': np.full(40, 1), 'y': np.linspace(-8, 8, 40)}
path_data['S_to_N_out'] = {'x': np.full(40, 3), 'y': np.linspace(-8, 8, 40)}
path_data['N_to_S_in'] = {'x': np.full(40, -1), 'y': np.linspace(8, -8, 40)}
path_data['N_to_S_out'] = {'x': np.full(40, -3), 'y': np.linspace(8, -8, 40)}
path_data['W_to_E_in'] = {'x': np.linspace(-8, 8, 40), 'y': np.full(40, -1)}
path_data['W_to_E_out'] = {'x': np.linspace(-8, 8, 40), 'y': np.full(40, -3)}
path_data['E_to_W_in'] = {'x': np.linspace(8, -8, 40), 'y': np.full(40, 1)}
path_data['E_to_W_out'] = {'x': np.linspace(8, -8, 40), 'y': np.full(40, 3)}

# 2. 우회전 (반지름 1)
path_data['W_to_S'] = {'x': np.concatenate([np.linspace(-8, -4, 10), -4 + 1*np.sin(t_rot), np.full(10, -3)]),
                       'y': np.concatenate([np.full(10, -3), -4 + 1*np.cos(t_rot), np.linspace(-4, -8, 10)])}
path_data['S_to_E'] = {'x': np.concatenate([np.full(10, 3), 4 - 1*np.cos(t_rot), np.linspace(4, 8, 10)]),
                       'y': np.concatenate([np.linspace(-8, -4, 10), -4 + 1*np.sin(t_rot), np.full(10, -3)])}
path_data['E_to_N'] = {'x': np.concatenate([np.linspace(8, 4, 10), 4 - 1*np.sin(t_rot), np.full(10, 3)]),
                       'y': np.concatenate([np.full(10, 3), 4 - 1*np.cos(t_rot), np.linspace(4, 8, 10)])}
path_data['N_to_W'] = {'x': np.concatenate([np.full(10, -3), -4 + 1*np.cos(t_rot), np.linspace(-4, -8, 10)]),
                       'y': np.concatenate([np.linspace(8, 4, 10), 4 - 1*np.sin(t_rot), np.full(10, 3)])}

# 3. 좌회전 (반지름 5)
path_data['W_to_N'] = {'x': np.concatenate([np.linspace(-8, -4, 10), -4 + 5*np.cos(t_rot+3*np.pi/2), np.full(10, 1)]),
                       'y': np.concatenate([np.full(10, -1), 4 + 5*np.sin(t_rot+3*np.pi/2), np.linspace(4, 8, 10)])}
path_data['S_to_W'] = {'x': np.concatenate([np.full(10, 1), -4 + 5*np.cos(t_rot), np.linspace(-4, -8, 10)]),
                       'y': np.concatenate([np.linspace(-8, -4, 10), -4 + 5*np.sin(t_rot), np.full(10, 1)])}
path_data['E_to_S'] = {'x': np.concatenate([np.linspace(8, 4, 10), 4 + 5*np.cos(t_rot+np.pi/2), np.full(10, -1)]),
                       'y': np.concatenate([np.full(10, 1), -4 + 5*np.sin(t_rot+np.pi/2), np.linspace(-4, -8, 10)])}
path_data['N_to_E'] = {'x': np.concatenate([np.full(10, -1), 4 + 5*np.cos(t_rot+np.pi), np.linspace(4, 8, 10)]),
                       'y': np.concatenate([np.linspace(8, 4, 10), 4 + 5*np.sin(t_rot+np.pi), np.full(10, -1)])}

# 가이드 라인 확인
for p in path_data.values():
    plt.plot(p['x'], p['y'], color='blue', lw=1, alpha=0.3)

# 교차로 중앙 영역 빨간 점선 사각형 (Conflict Zone Boundary)
# (-4, -4)에서 (4, 4)까지의 영역
rect_x = [-4, 4, 4, -4, -4]
rect_y = [-4, -4, 4, 4, -4]
plt.plot(rect_x, rect_y, color='red', linestyle='--', linewidth=2, zorder=25, label='Conflict Zone')

def draw_exit_arrow(x, y, dx, dy, color='white'):
    # 진출부임을 나타내기 위해 투명도를 살짝 높여 차선과 조화를 맞춤
    ax.arrow(x, y, dx, dy, head_width=0.4, head_length=0.6,
             fc=color, ec=color, alpha=0.4, zorder=15)

# --- 세로 진출 차로 (북/남 방향으로 나감) ---
# 북쪽으로 진출 (x=1, 3 / 위로)
draw_exit_arrow(1, 7, 0, 1.5)
draw_exit_arrow(3, 7, 0, 1.5)
# 남쪽으로 진출 (x=-1, -3 / 아래로)
draw_exit_arrow(-1, -7, 0, -1.5)
draw_exit_arrow(-3, -7, 0, -1.5)

# --- 가로 진출 차로 (동/서 방향으로 나감) ---
# 동쪽으로 진출 (y=-1, -3 / 오른쪽으로)
draw_exit_arrow(7, -1, 1.5, 0)
draw_exit_arrow(7, -3, 1.5, 0)
# 서쪽으로 진출 (y=1, 3 / 왼쪽으로)
draw_exit_arrow(-7, 1, -1.5, 0)
draw_exit_arrow(-7, 3, -1.5, 0)

'''
def on_click(event):
    if event.inaxes != ax: return

    # 1. 격자 크기 1x1 고정 (클릭 지점의 바닥 정수 좌표 추출)
    x_start = int(np.floor(event.xdata))
    y_start = int(np.floor(event.ydata))

    new_tile = (x_start, y_start)

    # 2. 중복 클릭 방지 (이미 저장된 타일이면 패스)
    if new_tile not in conflict_zones:
        conflict_zones.append(new_tile)

        # 3. 타일 시각화 (1x1 크기 사각형)
        tile_coords = [
            (x_start, y_start),
            (x_start + 1, y_start),
            (x_start + 1, y_start + 1),
            (x_start, y_start + 1)
        ]

        # 기존에 만든 add_zone 함수 활용
        add_zone(tile_coords, color='red')

        # 4. 결과 출력 (나중에 복사해서 쓰기 좋게 리스트 형태로 출력)
        print(f"\n[타일 추가] 현재 좌표: {new_tile}")
        print(f"현재 저장된 모든 좌표 리스트:")
        print(conflict_zones)

        fig.canvas.draw()
    else:
        print(f"이미 추가된 타일입니다: {new_tile}")


# 마우스 클릭 이벤트 연결
cid = fig.canvas.mpl_connect('button_press_event', on_click)

print("준비 완료! 맵 위를 클릭하여 1x1 충돌 타일을 설정하세요.")
'''

# 1. 직접 추출하신 16개 충돌 타일 좌표 리스트
conflict_zones = [
    (-4, 3), (-4, -4), (3, -4), (3, 3),   # 외곽 모서리 4지점
    (-1, 2), (0, 2),                      # 북쪽 직진/좌회전 교점
    (-3, 0), (-3, -1),                    # 서쪽 직진/좌회전 교점
    (-1, -3), (0, -3),                    # 남쪽 직진/좌회전 교점
    (2, -1), (2, 0),                      # 동쪽 직진/좌회전 교점
    (0, 0), (-1, 0), (-1, -1), (0, -1)    # 중앙 2x2 핵심 교차 구역
]

# 2. 리스트를 순회하며 1x1 타일 자동 생성
for tx, ty in conflict_zones:
    # 1x1 사각형의 네 꼭짓점 정의
    tile_coords = [
        (tx, ty),
        (tx + 1, ty),
        (tx + 1, ty + 1),
        (tx, ty + 1)
    ]
    # 기존 add_zone 함수를 호출하여 빨간색으로 표시
    add_zone(tile_coords, color='red')
'''
from matplotlib.animation import FuncAnimation
import matplotlib.font_manager as fm

# 1. 한글 폰트 설정 (Windows 기준 'Malgun Gothic')
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False  # 마이너스 기호 깨짐 방지

# 2. 데이터 통합
all_path_x = []
all_path_y = []
for name in path_data:
    all_path_x.extend(path_data[name]['x'])
    all_path_y.extend(path_data[name]['y'])

total_points = len(all_path_x)
car, = ax.plot([], [], 'ro', markersize=10, zorder=30)
status_text = ax.text(-9, 9, '', color='white', fontsize=12, fontweight='bold')

# 3. 제어 변수 수정
wait_counter = 0
current_idx = 0
last_tile = None  # 직전에 정지했던 타일을 기억해서 중복 정지 방지


def update(frame):
    global current_idx, wait_counter, last_tile

    if current_idx >= total_points:
        status_text.set_text("완주!")
        return car, status_text

    cx, cy = all_path_x[current_idx], all_path_y[current_idx]

    # --- 보정된 검사 로직 ---
    # 0.1 정도의 여유를 두어 타일 경계선에서도 잘 인식되도록 함
    current_tile = (int(np.floor(cx + 0.05)), int(np.floor(cy + 0.05)))

    is_in_conflict = current_tile in conflict_zones

    # 로직 설명: 충돌 구역에 진입했고 + 이 타일이 직전 정지 타일과 다르다면 정지
    if is_in_conflict and wait_counter == 0 and current_tile != last_tile:
        wait_counter = 30  # 1초 대기
        last_tile = current_tile  # 현재 타일을 '마지막 정지 타일'로 등록
        print(f"정지 발생! 타일 위치: {current_tile}")  # 디버깅용 출력

    if wait_counter > 0:
        wait_counter -= 1
        status_text.set_text(f"상태: 정지 중... ({wait_counter})")
        status_text.set_color('red')
    else:
        current_idx += 1
        status_text.set_text("상태: 주행 중")
        status_text.set_color('springgreen')
        # 타일을 완전히 벗어나면 last_tile 초기화 (선택 사항)
        if not is_in_conflict:
            last_tile = None

        if current_idx < total_points:
            car.set_data([all_path_x[current_idx]], [all_path_y[current_idx]])

    return car, status_text


ani = FuncAnimation(fig, update, frames=None, interval=30, blit=True, cache_frame_data=False)
'''
plt.show()