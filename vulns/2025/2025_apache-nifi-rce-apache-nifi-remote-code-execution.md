---
title: 'apache-nifi-rce: Apache NiFi - Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache NiFi
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/apache-nifi-rce.yaml
biupoc_url: https://poc.biu.life/ti/pEsOoR0h-ZXcfN78prJZ9g_BibBiLv2idvNUNKENMS5u9sk2_l30JTx6LACbaaHpp4ZeEzF0obuhA4o9kkwNggFEqWkhOel2kg
references:
- https://zeropath.com/blog/nifi-cve-2026-39816-privesc-rce
- https://labs.withsecure.com/tools/metasploit-modules-for-rce-in-apache-nifi-and-kong-api-gateway
- https://www.sonicwall.com/blog/apache-nifi-code-injection-cve-2023-34468-
- https://www.rapid7.com/db/modules/exploit/multi/http/apache_nifi_processor_rce/
- https://github.com/imjdl/Apache-NiFi-Api-RCE
- https://nvd.nist.gov/vuln/detail/cve-2023-34468
- https://www.sentinelone.com/vulnerability-database/cve-2023-34468/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:APACHE:NIFI-API-RCE.html
- https://docs.escape.tech/documentation/reference/vulnerabilities/apache_nifi_rce/
- https://github.com/mbadanoiu/CVE-2023-34468
- https://nifi.apache.org/security.html#CVE-2023-34468
- https://sploitus.com/exploit?id=DF0B883F-133D-5A63-AD0F-67B232C975A5
- https://cybersecuritynews.com/apache-nifi-rce-vulnerability/
- https://www.cyfirma.com/outofband/apache-nifi-cve-2023-34468-rce-vulnerability-analysis-and-exploitation/
---

# apache-nifi-rce: Apache NiFi - Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pEsOoR0h-ZXcfN78prJZ9g_BibBiLv2idvNUNKENMS5u9sk2_l30JTx6LACbaaHpp4ZeEzF0obuhA4o9kkwNggFEqWkhOel2kg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache NiFi
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Apache NiFi is designed for data streaming. It supports highly configurable data routing, transformation, and system mediation logic that indicate graphs. The system has unauthorized remote command execution vulnerability.

## PoC

```yaml
id: apache-nifi-rce

info:
  name: Apache NiFi - Remote Code Execution
  author: arliya
  severity: critical
  description: |
    Apache NiFi is designed for data streaming. It supports highly configurable data routing, transformation, and system mediation logic that indicate graphs. The system has unauthorized remote command execution vulnerability.
  reference:
    - https://github.com/imjdl/Apache-NiFi-Api-RCE
    - https://labs.withsecure.com/tools/metasploit-modules-for-rce-in-apache-nifi-and-kong-api-gateway
    - https://packetstormsecurity.com/files/160260/apache_nifi_processor_rce.rb.txt
  classification:
    cpe: cpe:2.3:a:apache:nifi:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: "title:\"NiFi\""
    product: nifi
    vendor: apache
  tags: packetstorm,apache,nifi,rce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/nifi-api/process-groups/root"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "revision"
          - "canRead"
          - "permissions"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200

    extractors:
      - type: json
        json:
          - .id
# digest: 490a0046304402202a20508e118f1e397ce2a8ff55d3b2a2eecf13f4a1fa51fc9ed0fcc16a9ab2f3022070e2bc1197ec1b5e39f1028b587790e965339aa819224c9f6dbe1cad7dfe3751:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apache-nifi-rce-apache-nifi-remote-code-execution.yaml`](../../pocs/2025/2025_apache-nifi-rce-apache-nifi-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/apache/apache-nifi-rce.yaml
- https://zeropath.com/blog/nifi-cve-2026-39816-privesc-rce
- https://labs.withsecure.com/tools/metasploit-modules-for-rce-in-apache-nifi-and-kong-api-gateway
- https://www.sonicwall.com/blog/apache-nifi-code-injection-cve-2023-34468-
- https://www.rapid7.com/db/modules/exploit/multi/http/apache_nifi_processor_rce/
- https://github.com/imjdl/Apache-NiFi-Api-RCE
- https://nvd.nist.gov/vuln/detail/cve-2023-34468
- https://www.sentinelone.com/vulnerability-database/cve-2023-34468/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:APACHE:NIFI-API-RCE.html
- https://docs.escape.tech/documentation/reference/vulnerabilities/apache_nifi_rce/
- https://github.com/mbadanoiu/CVE-2023-34468
- https://nifi.apache.org/security.html#CVE-2023-34468
- https://sploitus.com/exploit?id=DF0B883F-133D-5A63-AD0F-67B232C975A5
- https://cybersecuritynews.com/apache-nifi-rce-vulnerability/
- https://www.cyfirma.com/outofband/apache-nifi-cve-2023-34468-rce-vulnerability-analysis-and-exploitation/
