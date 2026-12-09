---
title: 'liferay-jsonws: Liferay /api/jsonws - API Exposed'
cve: ''
severity: 低危
type: ''
vendor: liferay
product: Liferay
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/liferay/liferay-jsonws.yaml
biupoc_url: https://poc.biu.life/ti/7PqOoV137p51HGkuR3wWBC32XVevKjAeOgmmbgrzUzWbBJFC8r9cB88LBHdvi-yZO5nVeaJ90RoDHE0bmms02w
references:
- https://learn.liferay.com/w/dxp/integration/headless-apis/using-liferay-as-a-headless-platform/consuming-apis/configuring-json-web-services
- https://liferay.dev/b/securing-the-api-jsonws-ui
- https://stackoverflow.com/questions/60579109/liferay-json-web-services-available-at-api-jsonws-is-open-access-for-any-user
- https://s4e.io/tools/liferay-jsonws-api-exposed-scanner
- https://www.sentinelone.com/vulnerability-database/cve-2020-7961/
- https://www.acunetix.com/vulnerabilities/web/unauthenticated-remote-code-execution-via-jsonws-in-liferay-7-2-0-ce-ga1/
- https://code-white.com/blog/2020-03-liferay-portal-json-vulns/
- https://www.rapid7.com/db/vulnerabilities/liferay-portal-cve-2020-7961/
- https://learn.liferay.com/kb-article/how-to-restrict-the-json-web-services-api-page
- https://infosecwriteups.com/why-every-scanner-missed-this-rce-reviving-cve-2020-7961-on-a-7-year-old-instance-of-liferay-a0d1c4af0738
- https://www.exploit-db.com/exploits/48332
---

# liferay-jsonws: Liferay /api/jsonws - API Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7PqOoV137p51HGkuR3wWBC32XVevKjAeOgmmbgrzUzWbBJFC8r9cB88LBHdvi-yZO5nVeaJ90RoDHE0bmms02w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Liferay
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Liferay /api/jsonws - API is Exposed.

## PoC

```yaml
id: liferay-jsonws

info:
  name: Liferay /api/jsonws - API Exposed
  author: DhiyaneshDk
  severity: low
  description: Liferay /api/jsonws - API is Exposed.
  reference:
    - https://github.com/ilmila/J2EEScan/blob/master/src/main/java/burp/j2ee/issues/impl/LiferayAPI.java
    - https://liferay.dev/blogs/-/blogs/securing-the-api-jsonws-ui?_com_liferay_blogs_web_portlet_BlogsPortlet_showFlags=true&scroll=_com_liferay_blogs_web_portlet_BlogsPortlet_discussionContainer
  classification:
    cpe: cpe:2.3:a:liferay:liferay_portal:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: liferay
    product: liferay_portal
    shodan-query: title:"Liferay"
  tags: liferay,exposure,api,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/jsonws"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - ".*<title>json-web-services-api<\\/title>.*"

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c7e6072d97c8105c002c2da214a07479269d06c07e14fcf94095247ce9fea0d90220084ec24cea8b5779e40eb138ffd2b7d2532d00456cdb4e5213ed17e3ae481f24:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_liferay-jsonws-liferay-api-jsonws-api-exposed.yaml`](../../pocs/2025/2025_liferay-jsonws-liferay-api-jsonws-api-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/liferay/liferay-jsonws.yaml
- https://learn.liferay.com/w/dxp/integration/headless-apis/using-liferay-as-a-headless-platform/consuming-apis/configuring-json-web-services
- https://liferay.dev/b/securing-the-api-jsonws-ui
- https://stackoverflow.com/questions/60579109/liferay-json-web-services-available-at-api-jsonws-is-open-access-for-any-user
- https://s4e.io/tools/liferay-jsonws-api-exposed-scanner
- https://www.sentinelone.com/vulnerability-database/cve-2020-7961/
- https://www.acunetix.com/vulnerabilities/web/unauthenticated-remote-code-execution-via-jsonws-in-liferay-7-2-0-ce-ga1/
- https://code-white.com/blog/2020-03-liferay-portal-json-vulns/
- https://www.rapid7.com/db/vulnerabilities/liferay-portal-cve-2020-7961/
- https://learn.liferay.com/kb-article/how-to-restrict-the-json-web-services-api-page
- https://infosecwriteups.com/why-every-scanner-missed-this-rce-reviving-cve-2020-7961-on-a-7-year-old-instance-of-liferay-a0d1c4af0738
- https://www.exploit-db.com/exploits/48332
