# 담곰고로케

농담곰이 하늘에서 떨어지는 고로케를 피하는 게임

![담곰고로케](docs/damgom-croquette.jpg)

## 게임 방법

- **이동**: `←` `→` 방향키 또는 `A` `D` 키
- **재시작**: `R` 키 (게임 오버 시)
- **종료**: `ESC` 키

## 설치 및 실행

```bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 게임 실행
python src/game.py
```

## 빌드 (실행 파일 생성)

```bash
pyinstaller 담곰고로케.spec
```

빌드된 앱은 `dist/` 폴더에 생성됩니다.

## 기술 스택

- Python 3
- pygame-ce
- Pillow
- PyInstaller
