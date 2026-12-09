---
title: 'ntfy-web-exposure: NTFY Web - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ntfy web
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntfy-web-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-9pyC2eSDdq9FbSy5K0JJK0z--WdtiuTfXpFBGQQoF-lXLWt2be6k9oRkfDGp9RBlk_wi5IWiIOK
references:
- https://pentest-tools.com/vulnerabilities-exploits/ntfy-web-exposure_26993
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntfy-web-exposure.yaml
- https://github.com/binwiederhier/ntfy/issues/1316
- https://cve.imfht.com/poc_detail/aaf1b7807403b796735f77fc9533587f76bc7e67
- https://cve.imfht.com/poc_detail/aaf1b7807403b796735f77fc9533587f76bc7e67?lang=en
---

# ntfy-web-exposure: NTFY Web - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-9pyC2eSDdq9FbSy5K0JJK0z--WdtiuTfXpFBGQQoF-lXLWt2be6k9oRkfDGp9RBlk_wi5IWiIOK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ntfy web
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Publicly exposed NTFY web interface allowing unauthorized publish or subscribe access.

## PoC

```yaml
id: ntfy-web-exposure

info:
  name: NTFY Web - Exposure
  author: DhiyaneshDk
  severity: medium
  description: |
    Publicly exposed NTFY web interface allowing unauthorized publish or subscribe access.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"ntfy.sh"
  tags: exposure,ntfy,web,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/settings"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>ntfy web</title>"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206add1b9db535c00508a479b383545a581e43465a952275f0d4b0d71ae43278d0022100f168b1ee5c982d7f7e80023b8c06cbd251a4fcc54d21844346a54880c76cd8e9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ntfy-web-exposure-ntfy-web-exposure.yaml`](../../pocs/2025/2025_ntfy-web-exposure-ntfy-web-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/ntfy-web-exposure_26993
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ntfy-web-exposure.yaml
- https://github.com/binwiederhier/ntfy/issues/1316
- https://cve.imfht.com/poc_detail/aaf1b7807403b796735f77fc9533587f76bc7e67
- https://cve.imfht.com/poc_detail/aaf1b7807403b796735f77fc9533587f76bc7e67?lang=en
