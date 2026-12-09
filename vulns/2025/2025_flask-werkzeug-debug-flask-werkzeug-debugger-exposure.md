---
title: 'flask-werkzeug-debug: Flask Werkzeug Debugger Exposure'
cve: ''
severity: 低危
type: ''
vendor: palletsprojects
product: Flask Werkzeug Debug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/flask-werkzeug-debug.yaml
biupoc_url: https://poc.biu.life/ti/GlaMQjL4kjoBt9lKvlwLVz73IFTmGCkhlSzHbtdPWRD5n_mbB-P_tACVAQEu9-tNAuqabnGd-9CSjpGlyh68qkz2m4A
references:
- https://flask.palletsprojects.com/en/stable/debugging/
- https://b33pl0g1c.medium.com/hacking-the-debugging-pin-of-a-flask-application-7364794c4948
- https://werkzeug.palletsprojects.com/en/stable/debug/
- https://github.com/wdahlenburg/werkzeug-debug-console-bypass
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/werkzeug.html
- https://www.rapid7.com/db/modules/exploit/multi/http/werkzeug_debug_rce/
- https://github.com/pallets/werkzeug/security/advisories/GHSA-2g68-c3qc-8985
- https://security.stackexchange.com/questions/140677/flask-debug-true-exploitation
- https://khant.dev/exploiting-insecure-flask-debugger-console.html
---

# flask-werkzeug-debug: Flask Werkzeug Debugger Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GlaMQjL4kjoBt9lKvlwLVz73IFTmGCkhlSzHbtdPWRD5n_mbB-P_tACVAQEu9-tNAuqabnGd-9CSjpGlyh68qkz2m4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Flask Werkzeug Debug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Flask Werkzeug Debugger is exposed.

## PoC

```yaml
id: flask-werkzeug-debug

info:
  name: Flask Werkzeug Debugger Exposure
  author: DhiyaneshDk
  severity: low
  description: Flask Werkzeug Debugger is exposed.
  classification:
    cpe: cpe:2.3:a:palletsprojects:werkzeug:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: palletsprojects
    product: werkzeug
    shodan-query: html:"Werkzeug powered traceback interpreter"
  tags: werkzeug,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Werkzeug powered traceback interpreter'

      - type: status
        status:
          - 500
# digest: 4a0a00473045022100d8f9e5dfbf8287338688a4cbda073ab3522938421182404b51fd9f620ec29a9102201cdce1c56fc520dd7fe7e2db82fb78d7e114b9ecfc2c11ef8e15b33a00652e95:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_flask-werkzeug-debug-flask-werkzeug-debugger-exposure.yaml`](../../pocs/2025/2025_flask-werkzeug-debug-flask-werkzeug-debugger-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/debug/flask-werkzeug-debug.yaml
- https://flask.palletsprojects.com/en/stable/debugging/
- https://b33pl0g1c.medium.com/hacking-the-debugging-pin-of-a-flask-application-7364794c4948
- https://werkzeug.palletsprojects.com/en/stable/debug/
- https://github.com/wdahlenburg/werkzeug-debug-console-bypass
- https://hacktricks.wiki/en/network-services-pentesting/pentesting-web/werkzeug.html
- https://www.rapid7.com/db/modules/exploit/multi/http/werkzeug_debug_rce/
- https://github.com/pallets/werkzeug/security/advisories/GHSA-2g68-c3qc-8985
- https://security.stackexchange.com/questions/140677/flask-debug-true-exploitation
- https://khant.dev/exploiting-insecure-flask-debugger-console.html
