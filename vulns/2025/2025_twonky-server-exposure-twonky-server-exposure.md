---
title: 'twonky-server-exposure: Twonky Server - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Twonky Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/twonky-server-exposure.yaml
biupoc_url: https://poc.biu.life/ti/Fn0wl1ZL7GYKk0STcegcfBQIP3uEklZt3Pu_tzcTjTSbg5ImFqmW3yG6FCVy2zEedqi0PNgBfU1TTql3
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/twonky_server_exposure/
- https://s4e.io/tools/twonky-server-exposure-scanner
- https://www.rapid7.com/blog/post/cve-2025-13315-cve-2025-13316-critical-twonky-server-authentication-bypass-not-fixed/
- https://www.sentinelone.com/vulnerability-database/cve-2025-13316/
- https://www.siteguarding.com/security-blog/critical-authentication-bypass-vulnerabilities-in-twonky-server-what-enterprise-security-teams-need-to-know-about-cve-2025-13315-and-cve-2025-13316/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-13315.yaml
- https://app.opencve.io/cve/?product=twonky_server&vendor=lynxtechnology
- https://cyberpress.org/twonky-server-critical-vulnerabilities/
- https://securityonline.info/zero-day-warning-unpatched-twonky-server-flaws-expose-media-to-total-takeover/
- https://www.bitsight.com/groma-explorer/lynxtechnology/twonkyserver
---

# twonky-server-exposure: Twonky Server - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fn0wl1ZL7GYKk0STcegcfBQIP3uEklZt3Pu_tzcTjTSbg5ImFqmW3yG6FCVy2zEedqi0PNgBfU1TTql3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Twonky Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Twonky Server is a media server software that allows streaming of multimedia content over DLNA/UPnP protocols. When exposed to the internet or an untrusted network without proper authentication or access restrictions, it may allow unauthorized users to browse and access media files, interact with server settings, or gather sensitive network information.

## PoC

```yaml
id: twonky-server-exposure

info:
  name: Twonky Server - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Twonky Server is a media server software that allows streaming of multimedia content over DLNA/UPnP protocols. When exposed to the internet or an untrusted network without proper authentication or access restrictions, it may allow unauthorized users to browse and access media files, interact with server settings, or gather sensitive network information.
  reference:
    - https://lynxtechnology.com/twonky-server.html
    - https://download.twonky.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:-915768386
  tags: twonky,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - "contains_all(body, '<title>TwonkyMedia</title>','Settings')"
          - "status_code == 200"
        condition: and
# digest: 4a0a0047304502204c70ea857f08f55e419a7a497f09223e384b21a8864bb99194855bf96abb4018022100e13446309f28456266d3c833222d7d5479d2ff1c4cdac4b99c2f1eb87d58f44d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_twonky-server-exposure-twonky-server-exposure.yaml`](../../pocs/2025/2025_twonky-server-exposure-twonky-server-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/twonky-server-exposure.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/twonky_server_exposure/
- https://s4e.io/tools/twonky-server-exposure-scanner
- https://www.rapid7.com/blog/post/cve-2025-13315-cve-2025-13316-critical-twonky-server-authentication-bypass-not-fixed/
- https://www.sentinelone.com/vulnerability-database/cve-2025-13316/
- https://www.siteguarding.com/security-blog/critical-authentication-bypass-vulnerabilities-in-twonky-server-what-enterprise-security-teams-need-to-know-about-cve-2025-13315-and-cve-2025-13316/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-13315.yaml
- https://app.opencve.io/cve/?product=twonky_server&vendor=lynxtechnology
- https://cyberpress.org/twonky-server-critical-vulnerabilities/
- https://securityonline.info/zero-day-warning-unpatched-twonky-server-flaws-expose-media-to-total-takeover/
- https://www.bitsight.com/groma-explorer/lynxtechnology/twonkyserver
