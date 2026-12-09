---
title: 宏景人力资源管理系统 SynToADService XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-09 15:13:02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kHjBCwb_xJTK14zHN3xt8zgazAdPra6Jkqhgi_YiqkDyHdCvjuEyNU-7Sqz8K_8IadmaGZBfgcbiAUGqtSf_MthEzLmqpiHZtuNykHkCCQd4Te5z34TNqwGCv3s4uw
references:
- https://cn-sec.com/archives/4144575.html
- https://zone.ci/secarticles/wx/498346.html
- https://idocdown.com/app/articles/blogs/detail/16105
- https://yunpan.plus/t/13060-1-1
- https://www.gm7.org/archives/41378
---

# 宏景人力资源管理系统 SynToADService XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kHjBCwb_xJTK14zHN3xt8zgazAdPra6Jkqhgi_YiqkDyHdCvjuEyNU-7Sqz8K_8IadmaGZBfgcbiAUGqtSf_MthEzLmqpiHZtuNykHkCCQd4Te5z34TNqwGCv3s4uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-09 15:13:02
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4144575.html
- https://zone.ci/secarticles/wx/498346.html
- https://idocdown.com/app/articles/blogs/detail/16105
- https://yunpan.plus/t/13060-1-1
- https://www.gm7.org/archives/41378
