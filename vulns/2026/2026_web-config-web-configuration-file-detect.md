---
title: 'web-config: Web Configuration File - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: web-config
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/web-config.yaml
biupoc_url: https://poc.biu.life/ti/1igWLhTbxC-OrKNiTg7-I66OCHSh1wp-MYkLt064r-n2AKSl1zODbbZFK0kDU-HnY7if0p2DVK5FX99dwkbq
references: []
---

# web-config: Web Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1igWLhTbxC-OrKNiTg7-I66OCHSh1wp-MYkLt064r-n2AKSl1zODbbZFK0kDU-HnY7if0p2DVK5FX99dwkbq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：web-config
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

Web configuration file was detected.

## PoC

```yaml
id: web-config

info:
  name: Web Configuration File - Detect
  author: Yash Anand @yashanand155,DhiyaneshDK
  severity: low
  description: Web configuration file was detected.
  reference:
    - https://github.com/imhunterand/ApachSAL/blob/main/assets/exploits.json
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 3.7
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: config,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/web.config'
      - '{{BaseURL}}/../../web.config'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - <configuration>
          - <system.webServer>
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022039a83c50fd0d7c9c140ed123082db6d7ef6db7de00e6e0f20fcccbe315a82558022100ac4d4a99c6346461686ab421170c1671f86c2fda54595e456db5306d832c2d8b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_web-config-web-configuration-file-detect.yaml`](../../pocs/2026/2026_web-config-web-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/web-config.yaml
- 无
