# 보호막 12에서 ~턴 제시 — 제시한 쪽 패 (검증 통과)

근거 자리 1,147,019개. 파일이 커서 40MB 조각으로 나눠 두었습니다. 다시 확인하려면 이 폴더에서:

```
cat present_턴_12.json.gz.part* > present_턴_12.json.gz
cat route.tgz.part* | tar xzf -
python3 ../../../shield_verify.py present_턴_12.json.gz
```
