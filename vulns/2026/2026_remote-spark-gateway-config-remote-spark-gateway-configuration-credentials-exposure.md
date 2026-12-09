---
title: 'remote-spark-gateway-config: Remote Spark Gateway Configuration/Credentials - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: remote-spark-gateway-config
published: '2026-03-25'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/remote-spark-gateway-config.yaml
biupoc_url: https://poc.biu.life/ti/-6WuvgPVp9cb0SIo7DyfoGoiwMlM_OKSH1iGmqicTU-xPcjLmf025eHZows3kSvoIE-gsGrcSU0tEL5Hb4vozQjltm173-6L-ZhZgMYiTMnkzs26EsdPKdULYgPFoEAWxQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/remote-spark-gateway-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/remote-spark-gateway-configuration-credentials-exposure_29037
- https://s4e.io/tools/remote-spark-gateway-configurationcredentials-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://cve.imfht.com/poc_detail/a47d30438c65ae2dc267752951c34a4dd390b024
---

# remote-spark-gateway-config: Remote Spark Gateway Configuration/Credentials - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-6WuvgPVp9cb0SIo7DyfoGoiwMlM_OKSH1iGmqicTU-xPcjLmf025eHZows3kSvoIE-gsGrcSU0tEL5Hb4vozQjltm173-6L-ZhZgMYiTMnkzs26EsdPKdULYgPFoEAWxQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：remote-spark-gateway-config
- **收录日期**：2026-03-25
- **PoC 状态**：Public

## 描述

Remote Spark Gateway config found via /gateway.conf.

## PoC

```yaml
id: remote-spark-gateway-config

info:
  name: Remote Spark Gateway Configuration/Credentials - Exposure
  author: domwhewell-sage
  severity: medium
  description: Remote Spark Gateway config found via /gateway.conf.
  reference:
    - https://docs.sparkview.info/books/sparkview-admin-manual/page/31-gateway
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"SparkView"
    fofa-query: body="sparkview"
  tags: config,exposure,remote-spark

http:
  - method: GET
    path:
      - "{{BaseURL}}/gateway.conf"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'regex("credSSP\s*=\s*", body) && regex("html\s*=\s*", body) && regex("port\s*=\s*", body)'
          - 'regex("password\s*=\s*", body)'
        condition: or

      - type: dsl
        dsl:
          - 'contains(content_type, "text/plain")'
          - 'status_code == 200'
          - '!contains_all(tolower(body), "<html", "<body")'
        condition: and
# digest: 4a0a00473045022062c07770db59643c1d5ad9d9aae55123d75fbe294a43c7d28d7151ccc5e7f0ad022100a93e69ddac5540cc6d7f383878e48a99dc723923691d6354e33f897513e5f819:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_remote-spark-gateway-config-remote-spark-gateway-configuration-credentials-exposure.yaml`](../../pocs/2026/2026_remote-spark-gateway-config-remote-spark-gateway-configuration-credentials-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/remote-spark-gateway-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/remote-spark-gateway-configuration-credentials-exposure_29037
- https://s4e.io/tools/remote-spark-gateway-configurationcredentials-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://cve.imfht.com/poc_detail/a47d30438c65ae2dc267752951c34a4dd390b024
