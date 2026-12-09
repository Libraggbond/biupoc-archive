---
title: 'file-mongodb-http-interface-enabled: MongoDB HTTP Interface Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: MongoDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-http-interface-enabled.yaml
biupoc_url: https://poc.biu.life/ti/XmIHM4ax4hPyGGU-msb9K6l1L21DFEmnscoBeSsGA9J3DRFyA0DZueI1yLReC1XKAfYBPbGFJLkJPSiWNYmcoHktYLZr0c-CzV7iomiX
references:
- https://www.acunetix.com/vulnerabilities/web/mongodb-http-status-interface/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-disable-rest-http-interface/view
- https://www.mongodb.com/community/forums/t/how-to-enable-http-in-mongodb/217823
- https://stackoverflow.com/questions/23446876/cannot-access-mongodb-through-browser-it-looks-like-you-are-trying-to-access-m
- https://www.mongodb.com/docs/manual/reference/configuration-options/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://dba.stackexchange.com/questions/109409/how-do-i-create-a-mongo-config-file-to-allow-access-to-http-on-port-28017
- https://ademirgabardo.wordpress.com/2016/02/07/how-to-access-http-interface-mongodb/
- https://www.mongodb.com/community/forums/t/mongodb-httpinterface/237414
- https://medium.com/mongoaudit/how-to-disable-mongodb-http-status-interface-and-rest-api-63e9686cb965
---

# file-mongodb-http-interface-enabled: MongoDB HTTP Interface Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XmIHM4ax4hPyGGU-msb9K6l1L21DFEmnscoBeSsGA9J3DRFyA0DZueI1yLReC1XKAfYBPbGFJLkJPSiWNYmcoHktYLZr0c-CzV7iomiX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：MongoDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the MongoDB HTTP interface is enabled in /etc/mongod.conf.

## PoC

```yaml
id: file-mongodb-http-interface-enabled

info:
  name: MongoDB HTTP Interface Enabled
  author: pussycat0x
  severity: high
  description: |
    Checks if the MongoDB HTTP interface is enabled in /etc/mongod.conf.
  remediation: |
    Set 'http.enabled: false' in /etc/mongod.conf and restart MongoDB.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
    - https://www.mongodb.com/docs/manual/reference/configuration-options/
  metadata:
    verified: true
  tags: mongodb,config,file,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "storage"
          - "operationProfiling"
        condition: and

      - type: word
        words:
          - "http:"
          - "enabled: true"
        condition: and
        negative: true
# digest: 490a00463044022076c30bae9d912985b3cbbeb47999bb78be1524cd88c218adc904b07a648328d902206cab1e318dfdec50a47cccd2cd4ecd104207b7afca3db3386551187e5be49517:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-mongodb-http-interface-enabled-mongodb-http-interface-enabled.yaml`](../../pocs/2025/2025_file-mongodb-http-interface-enabled-mongodb-http-interface-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/mongodb/file-mongodb-http-interface-enabled.yaml
- https://www.acunetix.com/vulnerabilities/web/mongodb-http-status-interface/
- https://oneuptime.com/blog/post/2026-03-31-mongodb-disable-rest-http-interface/view
- https://www.mongodb.com/community/forums/t/how-to-enable-http-in-mongodb/217823
- https://stackoverflow.com/questions/23446876/cannot-access-mongodb-through-browser-it-looks-like-you-are-trying-to-access-m
- https://www.mongodb.com/docs/manual/reference/configuration-options/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://dba.stackexchange.com/questions/109409/how-do-i-create-a-mongo-config-file-to-allow-access-to-http-on-port-28017
- https://ademirgabardo.wordpress.com/2016/02/07/how-to-access-http-interface-mongodb/
- https://www.mongodb.com/community/forums/t/mongodb-httpinterface/237414
- https://medium.com/mongoaudit/how-to-disable-mongodb-http-status-interface-and-rest-api-63e9686cb965
