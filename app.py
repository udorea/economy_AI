# 해당 코드에 이것을 쓴다고 선언합니다
import os
import requests
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# API 키 설정입니다
GOOGLE_API_KEY = ""

DEEPSEARCH_API_KEY = ""

# 라우팅 설명 index 페이지 렌더링
@app.route('/')
def index():
    return render_template('index.html')

# 뉴스 검색 API 엔드포인트(엔드포인트란? API가 요청을 받아 응답을 할 수 있는 URL 경로), deepsearch 사용
@app.route('/api/news', methods=['GET'])
def get_news():
    keyword = request.args.get('keyword', '')
    if not keyword:
        return jsonify({'error': '검색어를 입력해주세요.'}), 400

    # 딥서치 국내 뉴스 검색 API 호출
    url = "https://api-v2.deepsearch.com/v1/articles"
    params = {
        "keyword": keyword,
        "api_key": DEEPSEARCH_API_KEY,# 아까 발급받은 키 불어오기
        "page_size": 10,  # 가져올 뉴스 개수
        "sort": "date"    # 최신순 정렬
    }
    # 뉴스 검색이 안된다면 에러메시지 출력
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': f"뉴스 검색 실패: {str(e)}"}), 500

# 요약 API 엔드포인트, gemini 사용
@app.route('/api/summarize', methods=['POST'])
def summarize():
    data = request.json
    content = data.get('content', '')

    if not content:
        return jsonify({'error': '요약할 내용이 없습니다.'}), 400

    try:
        # API 키 설정 확인
        if not GOOGLE_API_KEY or "여기에" in GOOGLE_API_KEY:
             return jsonify({'error': 'Google API Key가 설정되지 않았습니다. app.py 파일에서 키를 수정해주세요.'}), 500

        # Gemini 설정 및 호출
        genai.configure(api_key=GOOGLE_API_KEY)
        
        # Gemini 버전 선택
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # gemini에게 명령
        prompt = f"다음 경제 뉴스 기사를 3줄로 핵심만 요약해줘:\n\n{content}" # 바꾸고 싶으면 바꾸세용
        response = model.generate_content(prompt)
        return jsonify({'summary': response.text})
    except Exception as e:
        return jsonify({'error': "요약 처리 중 오류가 발생했습니다."}), 500

# 포트 설정(충돌나면 실행안됨)
if __name__ == '__main__':
    app.run(debug=False, port=5000)