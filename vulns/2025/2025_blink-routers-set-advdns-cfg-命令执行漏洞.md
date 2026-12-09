---
title: BLINK routers set_AdvDns_cfg 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: BLINK routers
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2nvCKAMN5Pvn_vz0DjDl0apqhzKP0OUq4HWlSScFaqj4i1HO0zLHja2aNmr33W8O8KROCMrPNWCQhKod99p1H8cjEHEEnly_y1M
references:
- https://www.anquanke.com/post/id/308486
- https://securityonline.info/critical-blink-router-flaws-cvss-9-8-allow-remote-root-code-execution-via-unauthenticated-attacks/
- https://cert.kenet.or.ke/cve-2025-45987-blink-router-command-injection-vulnerability
- https://www.ameeba.com/blog/cve-2025-45988-command-injection-vulnerabilities-in-blink-routers/
- https://github.com/advisories/GHSA-w3j8-wxm5-xh7q
---

# BLINK routers set_AdvDns_cfg 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2nvCKAMN5Pvn_vz0DjDl0apqhzKP0OUq4HWlSScFaqj4i1HO0zLHja2aNmr33W8O8KROCMrPNWCQhKod99p1H8cjEHEEnly_y1M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：BLINK routers
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

BLINK routers 是BLINK公司生产的路由器设备。&nbsp;BLINK routers set_AdvDns_cfg接口存在命令执行漏洞，攻击者可执行任意命令获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/308486
- https://securityonline.info/critical-blink-router-flaws-cvss-9-8-allow-remote-root-code-execution-via-unauthenticated-attacks/
- https://cert.kenet.or.ke/cve-2025-45987-blink-router-command-injection-vulnerability
- https://www.ameeba.com/blog/cve-2025-45988-command-injection-vulnerabilities-in-blink-routers/
- https://github.com/advisories/GHSA-w3j8-wxm5-xh7q
