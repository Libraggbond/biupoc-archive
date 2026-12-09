---
title: 'telnet-service-misconfiguration: Check for Misconfigured Telnet Service'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Telnet Service
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/telnet-service-running.yaml
biupoc_url: https://poc.biu.life/ti/g-hKmoTR0yMxMyI8TwYhWON_PYRQszx40zCzTe7-tZB9NSXD1AT2V1-kvEf0QqScOzgGUaoze37tmlsbACSv8Xshf679ZshbtGpRVUa0WqQ
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://hackviser.com/tactics/pentesting/services/telnet
- https://www.offsec.com/metasploit-unleashed/scanner-telnet-auxiliary-modules/
- https://www.fortra.com/resources/vulnerabilities/telnet-detection
- https://www.rapid7.com/blog/post/2018/04/24/detect-network-devices-using-telnet/
- https://www.hackingarticles.in/penetration-testing-telnet-port-23/
- https://www.csoonline.com/article/4120997/trivial-telnet-authentication-bypass-exposes-devices-to-complete-takeover.html
- https://www.txone.com/blog/cve-2026-24061-gnu-inetutils-telnet-exploitation/
- https://labex.io/tutorials/nmap-nmap-scanning-and-telnet-access-596684
- https://www.vulncheck.com/blog/zyxel-telnet-vulns
---

# telnet-service-misconfiguration: Check for Misconfigured Telnet Service

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g-hKmoTR0yMxMyI8TwYhWON_PYRQszx40zCzTe7-tZB9NSXD1AT2V1-kvEf0QqScOzgGUaoze37tmlsbACSv8Xshf679ZshbtGpRVUa0WqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Telnet Service
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the Telnet service is misconfigured.

## PoC

```yaml
id: telnet-service-misconfiguration

info:
  name: Check for Misconfigured Telnet Service
  author: princechaddha
  severity: high
  description: Checks if the Telnet service is misconfigured.
  impact: |
    Misconfigured Telnet service can lead to security vulnerabilities.
  remediation: |
    Ensure Telnet service is either properly configured or disabled.
  tags: windows,telnet,service,misconfigured,code,windows-audit

self-contained: true

code:
  - pre-condition: |
      IsWindows();
    engine:
      - powershell.exe
    args:
      - -ExecutionPolicy
      - Bypass
    pattern: "*.ps1"
    source: |
      $service = Get-Service Telnet -ErrorAction SilentlyContinue;
      if ($service -and $service.Status -ne 'Running') { Write-Output 'Misconfigured' }

    matchers:
      - type: word
        words:
          - "Misconfigured"
# digest: 4b0a00483046022100ec5aa98b6d57d71190c8553d25c522a6710021a83381b77fbd757416346e77c0022100acb2bb7ff1e41904d838c0f985309e81af6e1831f2b22cc24364bcd75d6eec11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_telnet-service-misconfiguration-check-for-misconfigured-telnet-service.yaml`](../../pocs/2025/2025_telnet-service-misconfiguration-check-for-misconfigured-telnet-service.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/code/windows/audit/telnet-service-running.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://hackviser.com/tactics/pentesting/services/telnet
- https://www.offsec.com/metasploit-unleashed/scanner-telnet-auxiliary-modules/
- https://www.fortra.com/resources/vulnerabilities/telnet-detection
- https://www.rapid7.com/blog/post/2018/04/24/detect-network-devices-using-telnet/
- https://www.hackingarticles.in/penetration-testing-telnet-port-23/
- https://www.csoonline.com/article/4120997/trivial-telnet-authentication-bypass-exposes-devices-to-complete-takeover.html
- https://www.txone.com/blog/cve-2026-24061-gnu-inetutils-telnet-exploitation/
- https://labex.io/tutorials/nmap-nmap-scanning-and-telnet-access-596684
- https://www.vulncheck.com/blog/zyxel-telnet-vulns
