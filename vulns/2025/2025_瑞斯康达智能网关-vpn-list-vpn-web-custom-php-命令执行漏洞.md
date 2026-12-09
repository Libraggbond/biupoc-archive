---
title: 瑞斯康达智能网关 /vpn/list_vpn_web_custom.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 瑞斯康达智能网关
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WSmEsa2ilW4Ep9A3yPBfH9RU0BShTf3al8ObEPBu6WXwfbYNcRQUj9ihUsW7teaLcekXEviGjSz5Tu4kqSlmN3KYLeL4m-Y3VfvxplMnq4ykNR-pf2Ixf8kwlYylsaUgTi-T
references:
- https://avd.aliyun.com/detail?id=AVD-2024-7469
- https://nvd.nist.gov/vuln/detail/CVE-2024-7469
- https://vuldb.com/zh/?id.273562
- https://cn-sec.com/archives/3576235.html
- https://cve.imfht.com/detail/CVE-2024-7469
- http://16hangbo.com/jsrz/956.html
- https://www.ddpoc.com/DVB-2024-8303.html
- https://github.com/eeeeeeeeee-code/POC
- https://blog.csdn.net/qq_55213436/article/details/142215245
---

# 瑞斯康达智能网关 /vpn/list_vpn_web_custom.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WSmEsa2ilW4Ep9A3yPBfH9RU0BShTf3al8ObEPBu6WXwfbYNcRQUj9ihUsW7teaLcekXEviGjSz5Tu4kqSlmN3KYLeL4m-Y3VfvxplMnq4ykNR-pf2Ixf8kwlYylsaUgTi-T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：瑞斯康达智能网关
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

瑞斯康达智能网关是一款提供多种网络管理功能和服务的智能网关设备。其 /vpn/list_vpn_web_custom.php 接口存在命令执行漏洞，攻击者可以利用该漏洞在目标服务器上执行任意系统命令，可能导致服务器被完全控制，敏感数据泄露或服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-7469
- https://nvd.nist.gov/vuln/detail/CVE-2024-7469
- https://vuldb.com/zh/?id.273562
- https://cn-sec.com/archives/3576235.html
- https://cve.imfht.com/detail/CVE-2024-7469
- http://16hangbo.com/jsrz/956.html
- https://www.ddpoc.com/DVB-2024-8303.html
- https://github.com/eeeeeeeeee-code/POC
- https://blog.csdn.net/qq_55213436/article/details/142215245
