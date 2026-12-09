---
title: D-Link nas_sharing.cgi 命令注入
cve: ''
severity: 严重
type: 远程命令执行
vendor: d-link
product: D-Link
published: '2024-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sd4iTpwxWUqHlrkBa_sZ9IugpFr8UkmHlIUTyvQXteXkIC5BwTVHSuFPzczYqCquKFe1i5oAoPgKaQZV
references:
- https://www.ddpoc.com/DVB-2024-6658.html
---

# D-Link nas_sharing.cgi 命令注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sd4iTpwxWUqHlrkBa_sZ9IugpFr8UkmHlIUTyvQXteXkIC5BwTVHSuFPzczYqCquKFe1i5oAoPgKaQZV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：D-Link
- **收录日期**：2024-04-08
- **PoC 状态**：Not yet public

## 描述

在D-LinkDNS-320L、DNS-325、DNS-327L和DNS-340L中发现了一个被归类为关键的漏洞，至20240403已被确认存在。受影响的是组件HTTPGET RequestHandler的文件/cgi-bin/nas_sharing.cgi中的一个未知功能。对参数system的篡改导致命令注入。攻击者可以远程发动攻击。此漏洞标识符为VDB-259284。注意：此漏洞仅影响不再得到维护的产品。注意：供应商早期已被联系并立即确认该产品已达到生命周期终点，应该退役并更换。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6658.html
