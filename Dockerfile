FROM python:3.11

# 컨테이너 내 작업 디렉토리 설정
WORKDIR /code

# 의존성 파일 복사 및 설치
COPY requirements.txt /code/
RUN pip install --no-cache-dir -r requirements.txt

# 현재 폴더의 모든 코드를 컨테이너로 복사
COPY . /code/