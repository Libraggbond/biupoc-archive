---
title: 关于用友GRP-U8Cloud产品getUsersList及getNoteCode存在信息泄露漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: ''
published: '2026-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Bx7RuB6k5jEL7ejxKEgH4Wpmmvl4dB24RMBtIRgzJZau-t3vLHk5c2m6DjSmk3OKs7K_Ecwgz2tR0p4ztikdB5rCGcVxHtP2JcellGXDlDBefJPwoWQzXpYlbDq6rh_TqENRdHbk09lKjelyDdu6gMCFDWOY3v5bQ
references:
- https://security.yonyou.com/#/noticeInfo?id=
---

# 关于用友GRP-U8Cloud产品getUsersList及getNoteCode存在信息泄露漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Bx7RuB6k5jEL7ejxKEgH4Wpmmvl4dB24RMBtIRgzJZau-t3vLHk5c2m6DjSmk3OKs7K_Ecwgz2tR0p4ztikdB5rCGcVxHtP2JcellGXDlDBefJPwoWQzXpYlbDq6rh_TqENRdHbk09lKjelyDdu6gMCFDWOY3v5bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-09-02
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8Cloud产品下x/x/getUsersList及x/x/getNoteCode接口敏感信息泄露漏洞，攻击者通过匿名请求，然后构造参数，可获取项目的某些用户信息，存在安全风险。通过改造停用相关功能，校验token是否有效且在有效期，杜绝无token请求，解决以上的命令执行漏洞，降低相关的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.yonyou.com/#/noticeInfo?id=
