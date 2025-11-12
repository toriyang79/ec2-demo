# FastAPI 배포 연습용 예제

간단한 FastAPI 애플리케이션으로, 로컬 실행과 Docker 기반 배포 연습에 적합합니다.

## 기능
- 루트: `GET /` — 간단한 인사와 문서 링크 반환
- 헬스체크: `GET /healthz` — `{status: ok}` 반환
- 버전: `GET /version` — `APP_VERSION` 환경변수(기본 `0.1.0`) 표시
- 아이템 조회: `GET /items/{item_id}?q=...` — 경로/쿼리 파라미터 예시
- 에코: `POST /echo` — `{message: string}` 본문을 그대로 반환

## 로컬 실행 (uvicorn)
1) 가상환경 생성 및 활성화(선택)
```
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

2) 의존성 설치
```
pip install -r requirements.txt
```

3) 서버 실행
```
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

4) 브라우저에서 확인
- API 문서: http://localhost:8000/docs
- 헬스체크: http://localhost:8000/healthz

환경변수 예시:
```
export APP_VERSION=1.2.3  # Windows PowerShell: $env:APP_VERSION = "1.2.3"
```

## Docker 실행
이미지 빌드:
```
docker build -t fastapi-ec2-demo:latest .
```

컨테이너 실행:
```
docker run --rm -p 8000:8000 -e APP_VERSION=1.0.0 fastapi-ec2-demo:latest
```

## Docker Compose 실행
빌드 + 실행:
```
docker compose up --build
```

백그라운드 실행:
```
docker compose up -d --build
```

중지/정리:
```
docker compose down
```

버전 변경은 `compose.yml`의 `environment.APP_VERSION` 값을 수정하거나, 실행 시 환경변수로 덮어쓸 수 있습니다.

## EC2 배포 팁 (요약)
- 보안 그룹에서 인바운드 규칙에 TCP 8000(또는 Nginx 사용 시 80/443) 허용
- `tmux` 또는 `systemd`(또는 Docker)로 프로세스 관리
- 프로덕션에선 Nginx 리버스 프록시 + HTTPS(ACM/Let’s Encrypt) 권장

## 프로젝트 구조
```
.
├─ app/
│  └─ main.py        # FastAPI 엔트리
├─ requirements.txt  # 의존성
├─ Dockerfile        # 컨테이너 빌드 정의
├─ .dockerignore
├─ .gitignore
└─ README.md
```

## 간단한 테스트 예시 (curl)
```
curl http://localhost:8000/healthz
curl http://localhost:8000/items/123?q=hello
curl -X POST http://localhost:8000/echo -H "Content-Type: application/json" -d '{"message":"안녕하세요"}'
```
