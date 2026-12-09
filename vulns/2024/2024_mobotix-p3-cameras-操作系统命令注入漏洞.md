---
title: MOBOTIX P3 Cameras 操作系统命令注入漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: MOBOTIX P3 Cameras
published: '2024-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gdflzTB7QFRh3wK9_0peC3dH61BKU5SHn8W4if2bDFqSHNyV1MA8rO6SstRJMDtZh3EdylJFPjBUEu1yLALPiXh7u557oYVRDhGXTw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2023-34873
- https://cxsecurity.com/issue/WLB-2024020018
- https://www.mobotix.com/en/node/13391
- https://www.cisa.gov/news-events/ics-advisories/icsa-24-235-03
- https://github.com/advisories/GHSA-q84q-fh2m-2w47
- https://www.runzero.com/blog/mobotix/
- https://it4automation.com/security-alerts/mobotix-p3-and-mx6-cameras/
- https://cert.kenet.or.ke/cve-2023-34873-mobotix-camera-remote-code-execution-vulnerability
- https://www.tenable.com/cve/CVE-2023-34873
- https://www.isssource.com/mobotix-fixes-p3-mx6-cameras/
---

# MOBOTIX P3 Cameras 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gdflzTB7QFRh3wK9_0peC3dH61BKU5SHn8W4if2bDFqSHNyV1MA8rO6SstRJMDtZh3EdylJFPjBUEu1yLALPiXh7u557oYVRDhGXTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：MOBOTIX P3 Cameras
- **收录日期**：2024-02-10
- **PoC 状态**：Not yet public

## 描述

MOBOTIX P3 Cameras是MOBOTIX公司的一款网络摄像头。 MOBOTIX P3 Cameras存在操作系统命令注入漏洞，该漏洞源于发送到 /admin/tcpdump 的请求缺乏输入验证。攻击者利用该漏洞会导致远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2023-34873
- https://cxsecurity.com/issue/WLB-2024020018
- https://www.mobotix.com/en/node/13391
- https://www.cisa.gov/news-events/ics-advisories/icsa-24-235-03
- https://github.com/advisories/GHSA-q84q-fh2m-2w47
- https://www.runzero.com/blog/mobotix/
- https://it4automation.com/security-alerts/mobotix-p3-and-mx6-cameras/
- https://cert.kenet.or.ke/cve-2023-34873-mobotix-camera-remote-code-execution-vulnerability
- https://www.tenable.com/cve/CVE-2023-34873
- https://www.isssource.com/mobotix-fixes-p3-mx6-cameras/
