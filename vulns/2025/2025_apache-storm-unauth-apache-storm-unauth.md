---
title: 'apache-storm-unauth: Apache Storm Unauth'
cve: ''
severity: 中危
type: ''
vendor: apache
product: Apache Storm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-storm-unauth.yaml
biupoc_url: https://poc.biu.life/ti/0QPIR10z6sE20oz-EfuorD9R1xraMQcgXGe5BpFy_ooK2p5ZymGdkgysZL2OyA8eQbyvlVyZtg
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://storm.apache.org/releases/1.2.3/SECURITY.html
- https://storm.apache.org/security-model.html
- https://www.rapid7.com/db/modules/exploit/linux/misc/nimbus_gettopologyhistory_cmd_exec/
- https://nvd.nist.gov/vuln/detail/CVE-2026-41081
- https://github.com/projectdiscovery/nuclei-templates
- https://storm.apache.org/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTORM-16322970
---

# apache-storm-unauth: Apache Storm Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0QPIR10z6sE20oz-EfuorD9R1xraMQcgXGe5BpFy_ooK2p5ZymGdkgysZL2OyA8eQbyvlVyZtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Apache Storm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache Storm instance is exposed.

## PoC

```yaml
id: apache-storm-unauth

info:
  name: Apache Storm Unauth
  author: pikpikcu
  severity: medium
  description: Apache Storm instance is exposed.
  reference:
    - https://storm.apache.org/releases/current/STORM-UI-REST-API.html
  metadata:
    max-request: 1
  tags: apache,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/api/v1/cluster/summary'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"totalMem":'
          - '"stormVersion":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009240173d4a2921f99296be3e49bd3738cc68e6a90c02f000b8dd58d36744291702206f173376d50c70d700d83c347b5940c0535e0122ee64aaeca984193abb5cea91:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-storm-unauth-apache-storm-unauth.yaml`](../../pocs/2025/2025_apache-storm-unauth-apache-storm-unauth.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-storm-unauth.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
- https://storm.apache.org/releases/1.2.3/SECURITY.html
- https://storm.apache.org/security-model.html
- https://www.rapid7.com/db/modules/exploit/linux/misc/nimbus_gettopologyhistory_cmd_exec/
- https://nvd.nist.gov/vuln/detail/CVE-2026-41081
- https://github.com/projectdiscovery/nuclei-templates
- https://storm.apache.org/
- https://security.snyk.io/vuln/SNYK-JAVA-ORGAPACHESTORM-16322970
