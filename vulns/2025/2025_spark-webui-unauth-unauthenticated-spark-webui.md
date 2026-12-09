---
title: 'spark-webui-unauth: Unauthenticated Spark WebUI'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Spark WebUI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/spark-webui-unauth.yaml
biupoc_url: https://poc.biu.life/ti/i49Ck6SYR_Vmtu3U0cYjAYbWBs9iF1Y2uHnL316fwFWEgvuNUWcFJuyDyQkCHo4md9hccm9x7ZYcBkUgU8UNJtg
references:
- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/spark-webui-unauth.yaml
- https://spark.apache.org/docs/latest/security.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/13469
- https://s4e.io/tools/apache-spark-unauthorized-admin-access
- https://zhuanlan.zhihu.com/p/582553092
- https://medium.com/@yogenderpurohit20/how-to-enable-authentication-in-apache-spark-web-ui-d0b26149651a
---

# spark-webui-unauth: Unauthenticated Spark WebUI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i49Ck6SYR_Vmtu3U0cYjAYbWBs9iF1Y2uHnL316fwFWEgvuNUWcFJuyDyQkCHo4md9hccm9x7ZYcBkUgU8UNJtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Spark WebUI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Spark WebUI is exposed to external users without any authentication.

## PoC

```yaml
id: spark-webui-unauth

info:
  name: Unauthenticated Spark WebUI
  author: princechaddha
  severity: medium
  description: Spark WebUI is exposed to external users without any authentication.
  reference:
    - https://github.com/vulhub/vulhub/tree/master/spark/unacc
  metadata:
    max-request: 1
  tags: unauth,vulhub,spark,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - "<title>Spark Master at spark://"
          - "<strong>URL:</strong>"
        part: body
        condition: and
# digest: 490a00463044022038656b164ade62059193dde865f17a96b882726297473aa1c0b6fca7cfd70c0302201fa19083ef39e6016b90e4b0ddc8fefc9fd4eaee5253e30b90c7d0bcf6642420:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_spark-webui-unauth-unauthenticated-spark-webui.yaml`](../../pocs/2025/2025_spark-webui-unauth-unauthenticated-spark-webui.yaml)


## 参考链接

- https://www.invicti.com/web-application-vulnerabilities/apache-spark-web-ui-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/apache-spark-web-ui-unauthorized-access-vulnerability/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/spark-webui-unauth.yaml
- https://spark.apache.org/docs/latest/security.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/13469
- https://s4e.io/tools/apache-spark-unauthorized-admin-access
- https://zhuanlan.zhihu.com/p/582553092
- https://medium.com/@yogenderpurohit20/how-to-enable-authentication-in-apache-spark-web-ui-d0b26149651a
