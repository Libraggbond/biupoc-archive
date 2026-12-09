---
title: 中華電信｜HiCOS PKI Smart Card - OS Command Injection
cve: ''
severity: 高危
type: ''
vendor: ''
product: ''
published: '2026-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AWWZKC3GkAdty9kc7gtJkCuUJ3Upy1QakRH_szzIqHBZDKUEmWgN-ySbgeZwiRnedR0JcO-vTHiJYzNbvwq1PLJIVoDFlGWQwLmCZpXfaQ0EKw
references:
- https://www.twcert.org.tw/tw/cp-132-11532-0b727-1.html
---

# 中華電信｜HiCOS PKI Smart Card - OS Command Injection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AWWZKC3GkAdty9kc7gtJkCuUJ3Upy1QakRH_szzIqHBZDKUEmWgN-ySbgeZwiRnedR0JcO-vTHiJYzNbvwq1PLJIVoDFlGWQwLmCZpXfaQ0EKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **收录日期**：2026-12-09
- **PoC 状态**：Not yet public

## 描述

中華電信HiCOS PKI Smart Card之HiPKI Local SignServer存在OS命令注入漏洞，未經身分鑑別之遠端攻擊者可誘使使用者開啟惡意網頁，向本機服務送出特製請求，注入並以當前使用者權限於其主機上執行任意作業系統指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.twcert.org.tw/tw/cp-132-11532-0b727-1.html
