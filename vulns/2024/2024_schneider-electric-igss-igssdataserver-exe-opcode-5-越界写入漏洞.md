---
title: Schneider Electric IGSS IGSSdataServer.exe Opcode 5 越界写入漏洞
cve: ''
severity: 高危
type: Other
vendor: ''
product: Schneider Electric IGSS
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UvC--mCPaSYqKz-qJHO9DHo3qxqHPS_4taGY3PylKE9XHg2GFRFrgQx2GJLHve_B5MIkqCQ5pN7jd5Vb3TAspx4IBGpZFeSVeqLx65ZHPa0wB2b6Eoe6uuGQQKc
references:
- https://www.tenable.com/security/research/tra-2022-22
- https://igss.schneider-electric.com/security-notification-8-vulnerabilities-fixed-in-igss-data-server-in-v15/
- https://www.se.com/ww/en/work/support/cybersecurity/security-notifications/
- https://cvepremium.circl.lu/vuln/cve-2022-24324
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.SCADA:SCADA-ELECTRIC-BO.html
- https://www.hkcert.org/tc/security-bulletin/schneider-electric-interactive-graphical-scada-system-igss-buffer-overflow-vulnerability
- https://jvn.jp/vu/JVNVU94559502/index.html
---

# Schneider Electric IGSS IGSSdataServer.exe Opcode 5 越界写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UvC--mCPaSYqKz-qJHO9DHo3qxqHPS_4taGY3PylKE9XHg2GFRFrgQx2GJLHve_B5MIkqCQ5pN7jd5Vb3TAspx4IBGpZFeSVeqLx65ZHPa0wB2b6Eoe6uuGQQKc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Other
- **影响产品**：Schneider Electric IGSS
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

施耐德电气IGSS中存在越界写入漏洞。此漏洞是由于处理发送到IGSSDataServer.exe进程的Opcode 5 (ONL)消息时出现越界写入导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/security/research/tra-2022-22
- https://igss.schneider-electric.com/security-notification-8-vulnerabilities-fixed-in-igss-data-server-in-v15/
- https://www.se.com/ww/en/work/support/cybersecurity/security-notifications/
- https://cvepremium.circl.lu/vuln/cve-2022-24324
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.SCADA:SCADA-ELECTRIC-BO.html
- https://www.hkcert.org/tc/security-bulletin/schneider-electric-interactive-graphical-scada-system-igss-buffer-overflow-vulnerability
- https://jvn.jp/vu/JVNVU94559502/index.html
