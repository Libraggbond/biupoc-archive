---
title: Apache httpd server-status信息泄漏
cve: ''
severity: 中危
type: 信息泄漏
vendor: apache
product: Apache
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fkY-v8KatPwAVPvZh4GYjwuWbT2PXYCZaGvXcAR132lwrlRfDPjmTRz-F07VtOaOaCc9sNmO4AwXyyCYqGGT
references:
- https://www.ddpoc.com/DVB-2021-1107.html
---

# Apache httpd server-status信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fkY-v8KatPwAVPvZh4GYjwuWbT2PXYCZaGvXcAR132lwrlRfDPjmTRz-F07VtOaOaCc9sNmO4AwXyyCYqGGT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Apache
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apache 【漏洞描述】 apache有一个叫server-status的功能，为方便管理员检查服务器运行状态的。它是一个HTML页面，可以显示正在工作的进程数量，每个请求的状态，访问网站的客户端ip地址，正在被请求的页面。但是如果这个页面对公网开放，就会存在一些安全隐患，例如任何人口可以看到谁在访问网站，甚至包括一些本来隐藏的管理页面。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1107.html
