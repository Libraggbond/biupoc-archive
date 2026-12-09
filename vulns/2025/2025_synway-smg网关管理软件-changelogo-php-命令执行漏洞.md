---
title: Synway SMG网关管理软件 /changelogo.php 命令执行漏洞
cve: ''
severity: 严重
type: AI,命令执行,HW-2025
vendor: ''
product: Synway SMG网关管理软件
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CSnFq02QnUvsqhFZ2e-z76i5K4UvCehALbgGN3aT7VLDFyFcNw62IkziOQU9OcASWcYFDDx9pULMjr4c0mdLV4y9D24fNPwX8hUTq3dZk2dpXuOQHZMFoZCw
references:
- https://nosec.org/m/share/5889.html
- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.ddpoc.com/DVB-2025-8985.html
- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://www.vulncheck.com/advisories/synway-smg-gateway-management-software-os-command-injection-via-radius-address
---

# Synway SMG网关管理软件 /changelogo.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CSnFq02QnUvsqhFZ2e-z76i5K4UvCehALbgGN3aT7VLDFyFcNw62IkziOQU9OcASWcYFDDx9pULMjr4c0mdLV4y9D24fNPwX8hUTq3dZk2dpXuOQHZMFoZCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,命令执行,HW-2025
- **影响产品**：Synway SMG网关管理软件
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

杭州新威数字信息 SMG网关管理软件的 changelogo.php 文件存在命令执行漏洞，攻击者可以通过上传特制文件名的方式执行任意系统命令，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5889.html
- https://mrxn.net/jswz/synway-9-12ping-rce.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://www.ddpoc.com/DVB-2025-8985.html
- https://mrxn.net/jswz/synway-9-2radius-rce.html
- https://avd.aliyun.com/detail?id=AVD-2025-1448
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/synway/synwaysmg-radius-rce.yaml
- https://www.vulncheck.com/advisories/synway-smg-gateway-management-software-os-command-injection-via-radius-address
