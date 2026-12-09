---
title: YzmCMS /pay/index/pay_callback.html 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: yzmcms
product: YzmCMS
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cUEe53GYoeJnrtyPBDF0e62vG8W3X3_s-wMAJXZD83iBnuU5W5aGN8EHHnDkyr3rVmIeYwuGoOwN5-wGAFYsc25r-yYa9wt1OngAfPE
references:
- https://gobysec.net/updates#YzmCMS
---

# YzmCMS /pay/index/pay_callback.html 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cUEe53GYoeJnrtyPBDF0e62vG8W3X3_s-wMAJXZD83iBnuU5W5aGN8EHHnDkyr3rVmIeYwuGoOwN5-wGAFYsc25r-yYa9wt1OngAfPE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：YzmCMS
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

YzmCMS是一款基于YZMPHP开发的一套轻量级开源内容管理系统,YzmCMS简洁、安全、开源、免费,可运行在Linux、Windows、MacOSX、Solaris等各种平台上,专注为公司企业、个人站长快速建站提供解决方案。YzmCMS /pay/index/pay_callback.html接口存在远程命令执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#YzmCMS
