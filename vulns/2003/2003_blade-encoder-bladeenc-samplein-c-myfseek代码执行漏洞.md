---
title: Blade encoder (BladeEnc) samplein.c myFseek代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Blade encoder
published: '2003-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yxKctqxbKaLa5rMi0KUS7InWRqirMnJnt5BB9AgiE8rtLbKwoizyPEbaV-kZmQX4Ekj_kYoDealf0q9WHxD_O5RyKzhcySJwzuzYaBGyNQLL1br2
references: []
---

# Blade encoder (BladeEnc) samplein.c myFseek代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yxKctqxbKaLa5rMi0KUS7InWRqirMnJnt5BB9AgiE8rtLbKwoizyPEbaV-kZmQX4Ekj_kYoDealf0q9WHxD_O5RyKzhcySJwzuzYaBGyNQLL1br2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Blade encoder
- **收录日期**：2003-02-19
- **PoC 状态**：Not yet public

## 描述

Blade encoder (BladeEnc) 0.94.2及其之前版本中samplein.c的myFseek函数存在整数符号错误。远程攻击者可以借助一个带有“fmt”波块的负数偏移值执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
