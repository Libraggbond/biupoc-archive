---
title: 'credentials-json: Credentials File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: credentials-json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/credentials-json.yaml
biupoc_url: https://poc.biu.life/ti/_5pAnXl7bNNFq8AW9TckcEbOKfI4BG6JugJLEJBlXNaBujBR6XFV_5jg87RJ7rucujlZF7_kzuvMyxKQTA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
- https://www.darkreading.com/cybersecurity-operations/public-file-leaks-azure-activedirectory-credentials
- https://purple-ops.io/blog/azure-ad-json-leak
- https://docs.conan.io/2/reference/config_files/credentials.html
- https://www.resecurity.com/blog/article/azure-ad-client-secret-leak-the-keys-to-cloud
---

# credentials-json: Credentials File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_5pAnXl7bNNFq8AW9TckcEbOKfI4BG6JugJLEJBlXNaBujBR6XFV_5jg87RJ7rucujlZF7_kzuvMyxKQTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：credentials-json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Internal secret file is exposed.

## PoC

```yaml
id: credentials-json

info:
  name: Credentials File Disclosure
  author: ritikchaddha
  severity: medium
  description: Internal secret file is exposed.
  metadata:
    verified: true
    max-request: 2
    google-query: intitle:"index of" "credentials.json"
  tags: google,secret,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/credentials.json"
      - "{{BaseURL}}/assets/credentials.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"client_secret":'
          - '"client_id":'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220263f83b1745cc6479705cd8f3a3b050c9bcb6ec33bd79264f5ae0e81ebd169ef0220404e49ea7759075da4986629d47e0050fa6f24b51db1d9ac666bbe48ae064535:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_credentials-json-credentials-file-disclosure.yaml`](../../pocs/2025/2025_credentials-json-credentials-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/credentials-json.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
- https://www.darkreading.com/cybersecurity-operations/public-file-leaks-azure-activedirectory-credentials
- https://purple-ops.io/blog/azure-ad-json-leak
- https://docs.conan.io/2/reference/config_files/credentials.html
- https://www.resecurity.com/blog/article/azure-ad-client-secret-leak-the-keys-to-cloud
