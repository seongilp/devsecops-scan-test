# devsecops-scan-test

Trivy, Grype, CodeQL을 GitHub Actions에서 돌려 보기 위한 테스트 레포.

`app.py`, `requirements.txt`, `Dockerfile`은 스캐너가 탐지하도록 **의도적으로 취약하게** 작성했다. 배포하거나 재사용하지 말 것.
