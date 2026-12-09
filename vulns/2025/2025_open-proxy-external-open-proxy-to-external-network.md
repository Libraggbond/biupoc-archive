---
title: 'open-proxy-external: Open Proxy To External Network'
cve: ''
severity: 中危
type: ''
vendor: ''
product: open-proxy-external
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/proxy/open-proxy-external.yaml
biupoc_url: https://poc.biu.life/ti/n0wqe42qqbIzBtkq1UN00uf_vNEoqhUPLYbrQFZtMeeXJv2IQtyGkrEr7q4biQQbpJc-cU8B5l_4NWl5UYhah3AZ
references:
- https://github.com/vulnspace/nuclei-templates/blob/main/open-proxy-external.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/proxy/open-proxy-external.yaml
- https://s4e.io/tools/open-proxy-to-external-network-exposure-scanner
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.5
- https://www.scribd.com/document/750003702/nykaa
- https://jurnal.pcr.ac.id/index.php/jkt/article/download/6430/2262/18484
- https://www.researchgate.net/publication/392602650_ANALISIS_IMPLEMENTASI_NUCKLEI_VULNERABILITY_DAN_OWASP-ZAP_SCANNER_UNTUK_DETEKSI_KERENTANAN_KEAMANAN_SECURE_SYSTEM_PADA_PLATFORM_WEB_BASED
---

# open-proxy-external: Open Proxy To External Network

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n0wqe42qqbIzBtkq1UN00uf_vNEoqhUPLYbrQFZtMeeXJv2IQtyGkrEr7q4biQQbpJc-cU8B5l_4NWl5UYhah3AZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：open-proxy-external
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The host is configured as a proxy which allows access to other hosts on the external network.

## PoC

```yaml
id: open-proxy-external

info:
  name: Open Proxy To External Network
  author: gtrrnr
  severity: medium
  description: The host is configured as a proxy which allows access to other hosts on the external network.
  remediation: Disable the proxy or restrict configuration to only allow access to approved hosts/ports.
  reference:
    - https://en.wikipedia.org/wiki/Open_proxy
    - https://www.acunetix.com/vulnerabilities/web/apache-configured-to-run-as-proxy/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:N/A:N
    cvss-score: 5.8
    cwe-id: CWE-441
  metadata:
    max-request: 3
  tags: exposure,config,proxy,misconfig,vuln

http:
  - raw:
      - |+
        GET https://test.s3.amazonaws.com HTTP/1.1
        Host: test.s3.amazonaws.com

      - |+
        GET http://{{interactsh-url}} HTTP/1.1
        Host: {{interactsh-url}}

      - |+
        GET / HTTP/1.1
        Host: {{Hostname}}

    unsafe: true

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - contains_any(body_1, "<HostId>", "</HostId>")
          - contains(header_2, "X-Interactsh-Version")
        condition: and

      - type: dsl
        dsl:
          - '!contains(body_3, "<HostId>")'
          - '!contains(header_3, "X-Interactsh-Version")'
        condition: and
# digest: 4a0a004730450221009c334d422de259e9e0db330c1ae0037f0db60a76d589624d8403c934641f9cf802201aaedae19e8e25247022914f87483e932e12d2010635223a2401e97b75a6f5ba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_open-proxy-external-open-proxy-to-external-network.yaml`](../../pocs/2025/2025_open-proxy-external-open-proxy-to-external-network.yaml)


## 参考链接

- https://github.com/vulnspace/nuclei-templates/blob/main/open-proxy-external.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/proxy/open-proxy-external.yaml
- https://s4e.io/tools/open-proxy-to-external-network-exposure-scanner
- https://artemis-scanner.readthedocs.io/en/latest/user-guide/configuration.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.5
- https://www.scribd.com/document/750003702/nykaa
- https://jurnal.pcr.ac.id/index.php/jkt/article/download/6430/2262/18484
- https://www.researchgate.net/publication/392602650_ANALISIS_IMPLEMENTASI_NUCKLEI_VULNERABILITY_DAN_OWASP-ZAP_SCANNER_UNTUK_DETEKSI_KERENTANAN_KEAMANAN_SECURE_SYSTEM_PADA_PLATFORM_WEB_BASED
