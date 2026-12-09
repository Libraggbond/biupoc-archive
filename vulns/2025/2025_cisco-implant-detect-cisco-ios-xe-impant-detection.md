---
title: 'cisco-implant-detect: Cisco IOS XE - Impant Detection'
cve: ''
severity: 高危
type: ''
vendor: cisco
product: Cisco IOS XE
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/cisco-implant-detect.yaml
biupoc_url: https://poc.biu.life/ti/_guUzwIOE8ldtwy3L-sbFcMvPod0-1PKd8d341NTVTUHPBVjkykmZfWBbjlg18I3OlYI5Lj36TPqrAfvHyLVZDL_W0U8og
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/backdoor/cisco-implant-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/cisco-implant-detect.yaml
- https://github.com/fox-it/cisco-ios-xe-implant-detection
- https://vulncheck.com/blog/cisco-implants
- https://github.com/vulncheck-oss/cisco-ios-xe-implant-scanner
- https://blog.talosintelligence.com/active-exploitation-of-cisco-ios-xe-software/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-webui-privesc-j22SaA4z
- https://research.splunk.com/web/07c36cda-6567-43c3-bc1a-89dff61e2cd9/
---

# cisco-implant-detect: Cisco IOS XE - Impant Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_guUzwIOE8ldtwy3L-sbFcMvPod0-1PKd8d341NTVTUHPBVjkykmZfWBbjlg18I3OlYI5Lj36TPqrAfvHyLVZDL_W0U8og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Cisco IOS XE
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cisco is aware of active exploitation of a previously unknown vulnerability in the web UI feature of Cisco IOS XE Software when exposed to the internet or to untrusted networks. This vulnerability allows a remote, unauthenticated attacker to create an account on an affected system with privilege level 15 access. The attacker can then use that account to gain control of the affected system.

## PoC

```yaml
id: cisco-implant-detect

info:
  name: Cisco IOS XE - Impant Detection
  author: DhiyaneshDK,rxerium
  severity: critical
  description: |
    Cisco is aware of active exploitation of a previously unknown vulnerability in the web UI feature of Cisco IOS XE Software when exposed to the internet or to untrusted networks. This vulnerability allows a remote, unauthenticated attacker to create an account on an affected system with privilege level 15 access. The attacker can then use that account to gain control of the affected system.
  remediation: |
    Disable the HTTP server feature on internet-facing systems by running one of the following commands in global configuration mode: 'no ip http server' or 'no ip http secure-server'.
  reference:
    - https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-webui-privesc-j22SaA4z
    - https://www.bleepingcomputer.com/news/security/cisco-warns-of-new-ios-xe-zero-day-actively-exploited-in-attacks/
    - https://socradar.io/cisco-warns-of-exploitation-of-a-maximum-severity-zero-day-vulnerability-in-ios-xe-cve-2023-20198
    - https://github.com/vulncheck-oss/cisco-ios-xe-implant-scanner/blob/main/implant-scanner.go
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.html_hash:1076109428
    product: ios_xe
    vendor: cisco
  tags: backdoor,cisco,ios,kev,vuln

http:
  - raw:
      - |
        GET /webui HTTP/1.1
        Host: {{Hostname}}
      - |
        POST /webui/logoutconfirm.html?logon_hash=1 HTTP/1.1
        Host: {{Hostname}}
        Authorization: 0ff4fbf0ecffa77ce8d3852a29263e263838e9bb

    redirects: true
    max-redirects: 3

    matchers-condition: and
    matchers:
      - type: regex
        part: body_1
        regex:
          - 'webui-centerpanel-title'

      - type: regex
        part: body_2
        regex:
          - '^([a-f0-9]{18})\s*$'

      - type: dsl
        dsl:
          - status_code_2 == 200
# digest: 490a00463044022030e8dfb63625c4d993490159d4f5bd96f288558a17fdf6c527f2fefbcaee8f25022001a3d132a0222084a8d3b555742a32c6edd914e4f537dc749471606c1e99f984:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cisco-implant-detect-cisco-ios-xe-impant-detection.yaml`](../../pocs/2025/2025_cisco-implant-detect-cisco-ios-xe-impant-detection.yaml)


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/backdoor/cisco-implant-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/cisco-implant-detect.yaml
- https://github.com/fox-it/cisco-ios-xe-implant-detection
- https://vulncheck.com/blog/cisco-implants
- https://github.com/vulncheck-oss/cisco-ios-xe-implant-scanner
- https://blog.talosintelligence.com/active-exploitation-of-cisco-ios-xe-software/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-iosxe-webui-privesc-j22SaA4z
- https://research.splunk.com/web/07c36cda-6567-43c3-bc1a-89dff61e2cd9/
