---
title: 瑞斯康达智能网关 vpn_template_style.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 瑞斯康达智能网关
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XnB2eUsb3PJx82-q1pywZmR5ABosh0l_fcCGqqF2Rd9G06Y_y8jeEJIqcoiG6GB1ZkGRTl22UPrXnrheXI9KeEq2P366jexUNwXcysFjrfMxSdYpWO_opGZzfF70
references:
- https://www.ddpoc.com/DVB-2024-8303.html
- https://avd.aliyun.com/detail?id=AVD-2025-1536
- https://github.com/projectdiscovery/nuclei-templates/issues/11864
- https://pentest-tools.com/vulnerabilities-exploits/raisecom-gateway-vpn-template-stylephp-remote-command-execution_27285
- https://avd.aliyun.com/detail?id=AVD-2024-7470
- https://vuldb.com/vuln/296476
- https://cve.imfht.com/detail/CVE-2024-7470
- https://github.com/koishi0x01/CVE/blob/main/CVE_1.md
- https://www.ddpoc.com/DVB-2024-8042.html
- https://cn-sec.com/archives/3576235.html
---

# 瑞斯康达智能网关 vpn_template_style.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XnB2eUsb3PJx82-q1pywZmR5ABosh0l_fcCGqqF2Rd9G06Y_y8jeEJIqcoiG6GB1ZkGRTl22UPrXnrheXI9KeEq2P366jexUNwXcysFjrfMxSdYpWO_opGZzfF70) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：瑞斯康达智能网关
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

瑞斯康达智能网关是一款提供多种网络管理功能和服务的智能网关设备。其 vpn_template_style.php 接口存在命令执行漏洞，攻击者可以利用该漏洞在目标服务器上执行任意系统命令，可能导致服务器被完全控制，敏感数据泄露或服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8303.html
- https://avd.aliyun.com/detail?id=AVD-2025-1536
- https://github.com/projectdiscovery/nuclei-templates/issues/11864
- https://pentest-tools.com/vulnerabilities-exploits/raisecom-gateway-vpn-template-stylephp-remote-command-execution_27285
- https://avd.aliyun.com/detail?id=AVD-2024-7470
- https://vuldb.com/vuln/296476
- https://cve.imfht.com/detail/CVE-2024-7470
- https://github.com/koishi0x01/CVE/blob/main/CVE_1.md
- https://www.ddpoc.com/DVB-2024-8042.html
- https://cn-sec.com/archives/3576235.html
