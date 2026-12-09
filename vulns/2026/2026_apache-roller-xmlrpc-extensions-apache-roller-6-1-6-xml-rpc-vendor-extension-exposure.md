---
title: 'apache-roller-xmlrpc-extensions: Apache Roller < 6.1.6 - XML-RPC Vendor Extension Exposure'
cve: ''
severity: 高危
type: ''
vendor: apache
product: roller
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/apache-roller-xmlrpc-extensions.yaml
biupoc_url: https://poc.biu.life/ti/FP0UkpczlarDSWnrVbz9rf7lw_2BwEeE246xhC16_I-fkFmWN28TkU_Mj4XUGWgxq-ndqBq16mQJMgzY9lc1GTj1AknO9J_tJEs5TaRWlP1AyYMRg9dLMi41exR-51Mgnft95w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/apache-roller-xmlrpc-extensions.yaml
---

# apache-roller-xmlrpc-extensions: Apache Roller < 6.1.6 - XML-RPC Vendor Extension Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FP0UkpczlarDSWnrVbz9rf7lw_2BwEeE246xhC16_I-fkFmWN28TkU_Mj4XUGWgxq-ndqBq16mQJMgzY9lc1GTj1AknO9J_tJEs5TaRWlP1AyYMRg9dLMi41exR-51Mgnft95w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：roller
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

Apache Roller accepts XML-RPC vendor extension values before checking authorization. This template safely checks whether the XML-RPC endpoint parses a benign extension value; it does not deserialize an attacker-controlled object or demonstrate code execution. Apache assigned CVE-2026-129448 to versions through 6.1.4 and CVE-2026-82384 to the same issue in 6.1.5.

## PoC

```yaml
id: apache-roller-xmlrpc-extensions

info:
  name: Apache Roller < 6.1.6 - XML-RPC Vendor Extension Exposure
  author: alex700
  severity: critical
  description: |
    Apache Roller accepts XML-RPC vendor extension values before checking authorization. This template safely checks whether the XML-RPC endpoint parses a benign extension value; it does not deserialize an attacker-controlled object or demonstrate code execution. Apache assigned CVE-2026-129448                                to versions through 6.1.4 and CVE-2026-82384                                to the same issue in 6.1.5.
  impact: |
    An unauthenticated attacker may exploit unsafe deserialization in the exposed XML-RPC endpoint to execute code.
  remediation: |
    Upgrade to Apache Roller 6.1.6 or later. If immediate upgrade is not possible, disable XML-RPC vendor extensions in web.xml or remove the XML-RPC servlet mapping, then restart Roller.
  reference:
    - https://lists.apache.org/thread/lnz4s26tv6hdo03wngtdbpfj4hg4gtds
    - https://github.com/apache/roller/pull/171
    - https://www.cve.org/CVERecord?id=CVE-2026-129448
    - https://www.cve.org/CVERecord?id=CVE-2026-82384
  classification:
    cwe-id: CWE-502
  metadata:
    verified: true
    max-request: 2
    vendor: apache
    product: roller
    fofa-query: icon_hash="1690355665"
    shodan-query: icon_hash="1690355665"
  tags: apache,roller,xmlrpc,deserialization,rce

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}/roller-ui/login.rol"

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains_any(body, '/roller_j_security_check', '/roller-ui/styles/roller.css')"
        condition: and
        internal: true

  - raw:
      - |
        POST /roller-services/xmlrpc HTTP/1.1
        Host: {{Hostname}}
        Content-Type: text/xml

        <?xml version="1.0"?><methodCall xmlns:ex="http://ws.apache.org/xmlrpc/namespaces/extensions"><methodName>blogger.getUsersBlogs</methodName><params><param><value><ex:nil/></value></param></params></methodCall>

    matchers:
      - type: dsl
        dsl:
          - "status_code == 200"
          - "contains(content_type, 'text/xml')"
          - "contains_all(body, '<methodResponse', 'No method matching arguments: null')"
        condition: and
# digest: 4a0a0047304502206f37be0772a2680ddecc73e9f83a91d039bdeed9987228e8de2213b8ba5d3bf0022100b682c44cf386f82724571f1ac76f354b6d6e97403f390420b9c2280183c68e22:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-roller-xmlrpc-extensions-apache-roller-6-1-6-xml-rpc-vendor-extension-exposure.yaml`](../../pocs/2026/2026_apache-roller-xmlrpc-extensions-apache-roller-6-1-6-xml-rpc-vendor-extension-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/apache-roller-xmlrpc-extensions.yaml
