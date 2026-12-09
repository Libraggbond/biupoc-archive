---
title: 关于用友GRP-U8Cloud产品(api/xx/xxx)存在前台sql注入导致命令执行漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/emHYNOVwm9KGoLswY6xCyFeIJPwOtcMjNJVoiHmgWZeWFLpRIL3Rl-SZMAdSmOG11iQxHbNQGMaQFQ09P7hmYi8G1cWFNpfdQ3p_Cz10BD3_vFBf2t8utbhlDJhbC_EAZSDgSNSVUgMEzHVDpUOq54tE0wbjVn_kFRWMDDTCAD0
references:
- https://cn-sec.com/archives/4783357.html
- https://www.ufida168.com/case_detail/4007.html
- https://www.ufida168.com/case_detail/6191.html
- https://cn-sec.com/archives/4512741.html
- https://cn-sec.com/archives/4514844.html
- https://security.yonyou.com/#/noticeInfo?id=604
- https://www.ufida168.com/case_detail/2985.html
---

# 关于用友GRP-U8Cloud产品(api/xx/xxx)存在前台sql注入导致命令执行漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/emHYNOVwm9KGoLswY6xCyFeIJPwOtcMjNJVoiHmgWZeWFLpRIL3Rl-SZMAdSmOG11iQxHbNQGMaQFQ09P7hmYi8G1cWFNpfdQ3p_Cz10BD3_vFBf2t8utbhlDJhbC_EAZSDgSNSVUgMEzHVDpUOq54tE0wbjVn_kFRWMDDTCAD0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-07-07
- **PoC 状态**：Not yet public

## 描述

GRP-U8Cloud产品下api/gl/xxx接口存在命令执行漏洞，攻击者通过精心伪造的拼接入参，可以获得一定范围内的服务器权限，存在安全风险。经过确认，此接口对应的功能已启用，相关的接口进行作废处理，可以彻底解决此漏洞相关安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4783357.html
- https://www.ufida168.com/case_detail/4007.html
- https://www.ufida168.com/case_detail/6191.html
- https://cn-sec.com/archives/4512741.html
- https://cn-sec.com/archives/4514844.html
- https://security.yonyou.com/#/noticeInfo?id=604
- https://www.ufida168.com/case_detail/2985.html
