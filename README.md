# AI 경제 뉴스 만들기 
#### Google AI와 deepsearch API를 가져와 만들어보자!
---
해당 코드는 google gemini api와 deepsearch api를 사용하였습니다.
[Google AI Studio api 바로가기](https://aistudio.google.com/, "google api link")
[deepsearch api 바로가기](https://news.deepsearch.com/, "deepsearch api link")
<br>
README에서는 코드 변경점에 대해서만 다루겠습니다.
전체적인 코드는 주석으로 설명되어 있습니다.
<pre><code>
GOOGLE_API_KEY = ""

DEEPSEARCH_API_KEY = ""
</code></pre>
발급받은 API KEY를 해당 코드에 넣습니다.

app.py의 import가 없을것이니
pip install -r requirements.txt 를 터미널 창에 입력해주세요