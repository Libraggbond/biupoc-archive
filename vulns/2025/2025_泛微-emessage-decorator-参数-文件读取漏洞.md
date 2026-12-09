---
title: 泛微 Emessage / decorator 参数 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,两高一弱2025
vendor: 泛微
product: 泛微Emessage
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VgSRuIRW7oJdztZnTuuCN6UgNvNYxwf_F1lTGqRZEmP_mVKXvxRqP5_y-KTamJyPbQvlxi9frsIhDY5VosxA1DV8hndMIYoaER2V8T-pp7U
references:
- https://www.cnblogs.com/pursue-security/p/17775900.html
- https://www.ddpoc.com/poc/DVB-2023-5072.html
- https://cn-sec.com/archives/2010931.html
- https://github.com/SleepingBag945/dddd/releases
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/19
---

# 泛微 Emessage / decorator 参数 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VgSRuIRW7oJdztZnTuuCN6UgNvNYxwf_F1lTGqRZEmP_mVKXvxRqP5_y-KTamJyPbQvlxi9frsIhDY5VosxA1DV8hndMIYoaER2V8T-pp7U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,两高一弱2025
- **影响产品**：泛微Emessage
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

泛微 E-Message是一个相对纯净的沟通平台，联系人多是面向企业内部，没有弹窗广告，推送过来的都是工作信息。泛微 Emessage管理平台存在文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17775900.html
- https://www.ddpoc.com/poc/DVB-2023-5072.html
- https://cn-sec.com/archives/2010931.html
- https://github.com/SleepingBag945/dddd/releases
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/19
